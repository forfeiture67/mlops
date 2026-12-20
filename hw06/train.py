import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import torch, yaml
from torch.profiler import profile, ProfilerActivity, record_function
from torch.utils.data import DataLoader, random_split
from hw06.core.data import load_datasets
from hw06.core.model import DigitsClassifier
from hw06.core.train import seed_everything, evaluate, train_epoch


def fit(lr, hidden, epochs, trace=False):
    seed_everything(42)
    data, _ = load_datasets()
    train, val = random_split(
        data, [1150, 287], generator=torch.Generator().manual_seed(7)
    )
    loader = DataLoader(train, 64, shuffle=True)
    model = DigitsClassifier(hidden)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    losses = [train_epoch(model, loader, opt) for _ in range(epochs)]
    score = evaluate(model, DataLoader(val, 128))
    if trace:
        import copy

        net = copy.deepcopy(model)
        net.train()
        optimizer = torch.optim.Adam(net.parameters(), lr=lr)
        with profile(activities=[ProfilerActivity.CPU], record_shapes=True) as prof:
            with record_function("data_prep"):
                x, y = next(iter(loader))
            with record_function("forward"):
                logits = net(x)
            with record_function("loss"):
                loss = torch.nn.functional.cross_entropy(logits, y)
            with record_function("backward"):
                loss.backward()
            with record_function("optimizer_step"):
                optimizer.step()
        prof.export_chrome_trace("trace.json")
        Path("summary.txt").write_text(
            prof.key_averages().table(sort_by="self_cpu_time_total", row_limit=20)
        )
    return model, dict(val_accuracy=score, loss=losses[-1])


if __name__ == "__main__":
    params = yaml.safe_load(Path("params.yaml").read_text())
    model, metrics = fit(**params, trace=True)
    Path("metrics.json").write_text(json.dumps(metrics, indent=2))
    torch.save(model.state_dict(), "weights.pt")
