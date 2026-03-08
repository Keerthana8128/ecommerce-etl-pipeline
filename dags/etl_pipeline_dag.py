from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
import sys

# allow importing from /opt/airflow/etl
sys.path.append("/opt/airflow/etl")

from run_pipeline import main as run_pipeline_main

default_args = {
    "owner": "airflow",
    "start_date": datetime(2024, 1, 1),
    "retries": 1,
}

with DAG(
    dag_id="ecommerce_etl_pipeline_v3",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
) as dag:

    run_pipeline = PythonOperator(
        task_id="run_pipeline",
        python_callable=run_pipeline_main,
    )