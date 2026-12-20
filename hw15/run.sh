set -eu
export ORDERS_ROOT="$PWD/hw15"
export AIRFLOW_HOME="$(mktemp -d)"
export AIRFLOW__CORE__DAGS_FOLDER="$ORDERS_ROOT/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=False
export AIRFLOW__CORE__EXECUTOR=SequentialExecutor
airflow db migrate
rm -f "$ORDERS_ROOT/summary.json"
airflow dags test daily_orders 2025-01-02
python -c 'import json; assert json.load(open("hw15/summary.json"))==dict(orders=3,revenue_kopecks=45500,excluded=2)'
