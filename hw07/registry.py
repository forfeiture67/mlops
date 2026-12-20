import os, json
from pathlib import Path

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
import mlflow, mlflow.pytorch, torch, onnxruntime as ort, numpy as np, onnx
from hw06.train import fit, load_datasets
from mlflow import MlflowClient


def main():
    out = Path("hw07")
    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "sqlite:///hw07/local.db"))
    mlflow.set_experiment("digits-registry")
    c = MlflowClient()
    name = "digits-mlp"
    rows = []
    for hidden in [32, 64]:
        with mlflow.start_run() as run:
            params = dict(hidden=hidden, lr=0.01, epochs=6)
            model, metrics = fit(**params)
            mlflow.log_params(params)
            mlflow.log_metrics(metrics)
            torch.save(model.state_dict(), out / "state.pt")
            mlflow.log_artifact(str(out / "state.pt"), "weights")
            info = mlflow.pytorch.log_model(
                model.net,
                name="network",
                serialization_format="pickle",
                pip_requirements=["torch==2.8.0"],
            )
            v = mlflow.register_model(info.model_uri, name)
            rows.append(
                dict(**params, **metrics, version=v.version, run=run.info.run_id)
            )
    best = max(rows, key=lambda r: r["val_accuracy"])
    c.set_registered_model_alias(name, "champion", best["version"])
    net = mlflow.pytorch.load_model(f"models:/{name}@champion").eval()
    x, y = load_datasets()[1].tensors
    dest = out / "digits.onnx"
    torch.onnx.export(
        net,
        x[:2],
        str(dest),
        input_names=["pixels"],
        output_names=["logits"],
        dynamic_axes={"pixels": {0: "batch"}, "logits": {0: "batch"}},
        opset_version=17,
        dynamo=False,
    )
    onnx.checker.check_model(str(dest))
    pred = ort.InferenceSession(str(dest)).run(None, {"pixels": x.numpy()})[0]
    ref = net(x).detach().numpy()
    np.testing.assert_allclose(pred, ref, atol=1e-5, rtol=1e-5)
    assert np.array_equal(pred.argmax(1), ref.argmax(1))
    report = dict(
        runs=rows,
        champion=best["version"],
        samples=len(y),
        max_error=float(abs(pred - ref).max()),
        accuracy=float((pred.argmax(1) == y.numpy()).mean()),
    )
    (out / "parity.json").write_text(json.dumps(report, indent=2))
    print(report)


if __name__ == "__main__":
    main()
