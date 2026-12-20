import csv, json, os
from pathlib import Path
from datetime import datetime, timezone
from airflow.decorators import dag, task
from airflow.sensors.python import PythonSensor

root = Path(os.environ["ORDERS_ROOT"])


def ready():
    return (root / "orders.csv").is_file()


@dag(
    dag_id="daily_orders",
    start_date=datetime(2025, 1, 1, tzinfo=timezone.utc),
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
)
def orders():
    wait = PythonSensor(
        task_id="wait_for_csv", python_callable=ready, poke_interval=5, timeout=60
    )

    @task
    def extract():
        with (root / "orders.csv").open() as f:
            return list(csv.DictReader(f))

    @task
    def transform(rows):
        sales = {}
        for row in rows:
            q, p = int(row["qty"]), int(row["price_kopecks"])
            if q > 0 and p >= 0:
                sales[row["id"]] = q * p
        return {
            "orders": len(sales),
            "revenue_kopecks": sum(sales.values()),
            "excluded": len(rows) - len(sales),
        }

    @task
    def load(summary):
        (root / "summary.json").write_text(json.dumps(summary, indent=2))

    raw = extract()
    wait >> raw
    load(transform(raw))


daily = orders()
