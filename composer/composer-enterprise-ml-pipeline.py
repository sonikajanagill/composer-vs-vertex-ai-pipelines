"""
Enterprise ML Pipeline DAG for Cloud Composer

This DAG demonstrates macro-orchestration patterns:
- Multi-source data extraction
- Data quality validation
- Compliance checks
- Triggering Vertex AI Pipeline for ML training

Author: Sonika Janagill
Article: https://sonikajanagill.com/blog/composer-vs-vertex-ai-pipelines
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.providers.google.cloud.transfers.gcs_to_postgres import GCSToPostgresOperator
from airflow.operators.email import EmailOperator
from airflow.providers.google.cloud.operators.vertex_ai.custom_job import (
    CreateCustomTrainingJobOperator
)
from airflow.utils.dates import days_ago

# Default arguments for the DAG
default_args = {
    'owner': 'ml-team',
    'depends_on_past': False,
    'start_date': days_ago(1),
    'email': ['ml-team@example.com'],
    'email_on_failure': True,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

# DAG definition
dag = DAG(
    'enterprise_ml_pipeline',
    default_args=default_args,
    description='Enterprise ML pipeline with data validation and Vertex AI integration',
    schedule_interval='@weekly',
    catchup=False,
    tags=['ml', 'vertex-ai', 'production'],
)

# Configuration
GCP_PROJECT_ID = "{{ var.value.gcp_project_id }}"
GCS_BUCKET = "{{ var.value.gcs_bucket }}"
REGION = "us-central1"


# Task 1: Extract sales data
extract_sales = BashOperator(
    task_id='extract_sales_data',
    bash_command="""
    # Extract sales data from source system
    echo "Extracting sales data..."
    
    # Example: BigQuery export to GCS
    bq extract \
        --destination_format=CSV \
        --compression=GZIP \
        '{{ var.value.gcp_project_id }}:sales_dataset.transactions' \
        'gs://{{ var.value.gcs_bucket }}/raw/sales_{{ ds }}.csv.gz'
    
    echo "Sales data extraction complete"
    """,
    dag=dag,
)

# Task 2: Extract marketing data
extract_marketing = GCSToPostgresOperator(
    task_id='extract_marketing',
    postgres_conn_id='marketing_db',
    bucket=GCS_BUCKET,
    filename='raw/marketing_{{ ds }}.csv',
    postgres_table='staging.marketing_data',
    dag=dag,
)


# Task 3: Validate data quality
def validate_data_quality(**context):
    """
    Validate data quality and completeness
    
    Production implementation should include:
    - Schema validation
    - Null checks
    - Data distribution checks
    - Anomaly detection
    """
    import logging
    from google.cloud import storage
    
    logger = logging.getLogger(__name__)
    
    # Get execution date from context
    execution_date = context['ds']
    
    logger.info(f"Validating data for {execution_date}")
    
    # Example validation checks
    validation_results = {
        'sales_record_count': 1000000,  # Example
        'marketing_record_count': 50000,
        'schema_valid': True,
        'null_percentage': 0.01,
        'data_quality_score': 0.98
    }
    
    # Push results to XCom for downstream tasks
    context['task_instance'].xcom_push(
        key='validation_results',
        value=validation_results
    )
    
    # Fail if quality is below threshold
    if validation_results['data_quality_score'] < 0.95:
        raise ValueError(
            f"Data quality score {validation_results['data_quality_score']} "
            f"below threshold 0.95"
        )
    
    logger.info("Data validation passed")
    return validation_results


data_validation = PythonOperator(
    task_id='validate_data_quality',
    python_callable=validate_data_quality,
    provide_context=True,
    dag=dag,
)


# Task 4: Compliance notification
compliance_check = EmailOperator(
    task_id='notify_compliance_team',
    to='compliance@example.com',
    subject='ML Pipeline Data Validation Complete - {{ ds }}',
    html_content="""
    <h3>ML Pipeline Data Validation Report</h3>
    <p>Execution Date: {{ ds }}</p>
    <p>Data validation completed successfully.</p>
    <p>Quality Score: {{ task_instance.xcom_pull(task_ids='validate_data_quality', key='validation_results')['data_quality_score'] }}</p>
    <p>Ready for ML training.</p>
    """,
    dag=dag,
)


# Task 5: Trigger Vertex AI training pipeline
# This is the glue between Composer and Vertex AI
trigger_vertex_training = CreateCustomTrainingJobOperator(
    task_id='start_vertex_ai_pipeline',
    project_id=GCP_PROJECT_ID,
    region=REGION,
    display_name=f'ml-training-pipeline-{{{{ ds }}}}',
    
    # Container specification
    worker_pool_specs=[{
        'machine_spec': {
            'machine_type': 'n1-standard-4',
        },
        'replica_count': 1,
        'container_spec': {
            'image_uri': f'gcr.io/{GCP_PROJECT_ID}/ml-trainer:latest',
            'args': [
                '--data-path', f'gs://{GCS_BUCKET}/processed/{{{{ ds }}}}',
                '--model-output', f'gs://{GCS_BUCKET}/models/{{{{ ds }}}}',
                '--experiment-name', 'enterprise-ml-experiment',
            ],
        },
    }],
    
    # Model serving configuration
    model_display_name=f'ml-model-{{{{ ds }}}}',
    model_serving_container_image_uri=f'gcr.io/{GCP_PROJECT_ID}/ml-serve:latest',
    
    # Staging bucket for Vertex AI
    staging_bucket=f'gs://{GCS_BUCKET}/staging',
    
    dag=dag,
)


# Define task dependencies
# Linear flow: extract → extract → validate → notify → train
extract_sales >> data_validation
extract_marketing >> data_validation
data_validation >> compliance_check
compliance_check >> trigger_vertex_training


# Optional: Add monitoring and alerting
def send_pipeline_metrics(**context):
    """Send pipeline metrics to monitoring system"""
    import logging
    from google.cloud import monitoring_v3
    
    logger = logging.getLogger(__name__)
    
    # Example: Send custom metrics to Cloud Monitoring
    # In production, track execution time, data volumes, etc.
    
    logger.info("Pipeline metrics sent to monitoring")
    

monitoring_task = PythonOperator(
    task_id='send_metrics',
    python_callable=send_pipeline_metrics,
    provide_context=True,
    trigger_rule='all_done',  # Run regardless of upstream success/failure
    dag=dag,
)

# Add monitoring as final task
trigger_vertex_training >> monitoring_task


"""
PRODUCTION CONSIDERATIONS:

1. Error Handling:
   - Implement custom retry logic for external API calls
   - Add failure callbacks for critical alerts
   - Use Airflow's SLA features for monitoring

2. Data Validation:
   - Integrate with Great Expectations or Deequ
   - Implement schema evolution handling
   - Add data drift detection

3. Security:
   - Use Airflow Connections for credentials
   - Enable audit logging
   - Implement least-privilege IAM roles

4. Cost Optimization:
   - Use preemptible VMs for training where possible
   - Implement data partitioning strategies
   - Monitor and optimize Composer environment size

5. Testing:
   - Unit test Python callables separately
   - Integration test DAG structure with pytest-airflow
   - Validate with sample data in dev environment

USAGE:
1. Set Airflow variables:
   - gcp_project_id: Your GCP project
   - gcs_bucket: Your staging bucket
   
2. Deploy to Composer:
   gcloud composer environments storage dags import \
     --environment=your-environment \
     --location=us-central1 \
     --source=enterprise_ml_pipeline.py

3. Trigger manually or wait for schedule:
   gcloud composer environments run your-environment \
     --location=us-central1 \
     dags trigger -- enterprise_ml_pipeline
"""
