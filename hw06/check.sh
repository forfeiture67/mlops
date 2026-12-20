set -euo pipefail
export DVC_NO_ANALYTICS=1 MLFLOW_DISABLE_TELEMETRY=true
cd hw06
dvc repro --force
dvc exp run -S lr=0.001
dvc exp run -S lr=0.01
dvc exp show --csv > experiments.csv
python -c 'import json; assert json.load(open("metrics.json"))["val_accuracy"] > 0.85'
cd ..
python -m hw07.registry
python -c 'import json; p=json.load(open("hw07/parity.json")); assert p["accuracy"]>.9 and p["samples"]==360 and len(p["runs"])==2'
