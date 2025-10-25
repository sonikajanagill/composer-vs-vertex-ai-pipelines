"""E-commerce data pipeline DAG for Cloud Composer."""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.google.cloud.operators.gcs import GCSListObjectsOperator

default_args = {
    "owner": "ecommerce-team",
    "start_date": datetime(2024, 1, 1),
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

dag = DAG(
    "ecommerce_data_pipeline",
    default_args=default_args,
    description="E-commerce data collection and preparation",
    schedule_interval="0 0 * * *",
    catchup=False,
)


def collect_user_events():
    """Collect user behavior events."""
    print("Collecting user events from analytics...")


def collect_product_data():
    """Collect product catalog data."""
    print("Collecting product data...")


def merge_datasets():
    """Merge all datasets."""
    print("Merging datasets...")


collect_events_task = PythonOperator(
    task_id="collect_user_events",
    python_callable=collect_user_events,
    dag=dag,
)

collect_products_task = PythonOperator(
    task_id="collect_product_data",
    python_callable=collect_product_data,
    dag=dag,
)

merge_task = PythonOperator(
    task_id="merge_datasets",
    python_callable=merge_datasets,
    dag=dag,
)

[collect_events_task, collect_products_task] >> merge_task
