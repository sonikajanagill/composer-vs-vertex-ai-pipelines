"""Enterprise ML Pipeline DAG for Cloud Composer."""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.google.cloud.operators.vertex_ai.pipeline import (
    CreatePipelineJobOperator,
)

default_args = {
    "owner": "data-team",
    "start_date": datetime(2024, 1, 1),
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "enterprise_ml_pipeline",
    default_args=default_args,
    description="Enterprise ML pipeline with data validation",
    schedule_interval="0 2 * * *",  # Daily at 2 AM
    catchup=False,
)


def validate_data():
    """Validate input data."""
    print("Validating data...")


def preprocess_data():
    """Preprocess data."""
    print("Preprocessing data...")


validate_task = PythonOperator(
    task_id="validate_data",
    python_callable=validate_data,
    dag=dag,
)

preprocess_task = PythonOperator(
    task_id="preprocess_data",
    python_callable=preprocess_data,
    dag=dag,
)

validate_task >> preprocess_task
