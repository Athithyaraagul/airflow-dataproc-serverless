from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.google.cloud.operators.dataproc import DataprocCreateBatchOperator
from airflow.operators.empty import EmptyOperator
import os
from dotenv import load_dotenv
load_dotenv()

# Configuration

PROJECT_ID = os.getenv("PROJECT_ID")
REGION = os.getenv("REGION", "asia-south1")
GCS_PYSPARK_URI = os.getenv("GCS_PYSPARK_URI")
GCS_CSV_PATH = os.getenv("GCS_CSV_PATH")
SERVICE_ACCOUNT = os.getenv("SERVICE_ACCOUNT")

# Default DAG arguments

default_args = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

# DAG definition

with DAG(
    dag_id="dataproc_serverless_pyspark_people_csv",
    description="Run Dataproc Serverless PySpark job reading people.csv from GCS",
    default_args=default_args,
    start_date=datetime(2025, 1, 1),
    schedule_interval="*/10 * * * *",
    catchup=False,
    tags=["dataproc", "serverless", "pyspark"],
) as dag:

    start_task = EmptyOperator(task_id="start")

    dataproc_batch_config = {
        "pyspark_batch": {
            "main_python_file_uri": GCS_PYSPARK_URI,
            "args": [
                GCS_CSV_PATH
            ],
        },
        "environment_config": {
            "execution_config": {
                "service_account": SERVICE_ACCOUNT,
            }
        },
    }

    run_serverless_pyspark = DataprocCreateBatchOperator(
    task_id="run_pyspark_serverless",
    project_id=PROJECT_ID,
    region=REGION,
    batch=dataproc_batch_config,
    batch_id="airflow-pyspark-{{ ts_nodash | lower | replace('t', '-') }}",
    )

    end_task = EmptyOperator(task_id="end")

    start_task >> run_serverless_pyspark >> end_task