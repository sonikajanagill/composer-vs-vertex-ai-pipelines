"""
ML Training Pipeline for Vertex AI Pipelines

This pipeline demonstrates micro-orchestration patterns:
- Reusable component architecture
- Native Vertex AI Experiments integration
- Conditional deployment based on metrics
- Model Registry integration

Author: Sonika Janagill
Article: https://sonikajanagill.com/blog/composer-vs-vertex-ai-pipelines
"""

from typing import NamedTuple
from kfp import dsl
from kfp.dsl import component, pipeline, Input, Output, Dataset, Model, Metrics
from google_cloud_pipeline_components.v1.model_evaluation import ModelEvaluationOp
from google_cloud_pipeline_components.v1.endpoint import (
    EndpointCreateOp,
    ModelDeployOp,
)

# Base image with required dependencies
BASE_IMAGE = "gcr.io/deeplearning-platform-release/tf2-cpu.2-12:latest"


@component(
    base_image=BASE_IMAGE,
    packages_to_install=["google-cloud-aiplatform==1.38.0", "pandas", "scikit-learn"]
)
def train_model(
    dataset_path: str,
    model_output_path: Output[Model],
    project_id: str,
    experiment_name: str,
    hyperparameters: dict,
    metrics: Output[Metrics],
) -> NamedTuple('Outputs', [('model_uri', str), ('accuracy', float)]):
    """
    Train ML model with Vertex AI experiment tracking
    
    Args:
        dataset_path: GCS path to training data
        model_output_path: Output path for trained model
        project_id: GCP project ID
        experiment_name: Name of Vertex AI Experiment
        hyperparameters: Dict of hyperparameters
        metrics: Output metrics for tracking
        
    Returns:
        Tuple of (model_uri, accuracy)
    """
    import logging
    from google.cloud import aiplatform
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import accuracy_score, precision_score, recall_score
    import pickle
    import os
    
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    # Initialize Vertex AI
    aiplatform.init(project=project_id, location="us-central1")
    
    logger.info(f"Starting training with hyperparameters: {hyperparameters}")
    
    # Create or get experiment
    experiment = aiplatform.Experiment.get_or_create(
        experiment_name=experiment_name,
        description="ML model training experiments"
    )
    
    # Start experiment run with auto-logging
    with aiplatform.start_run(run=f"training-run-{aiplatform.get_experiment_run_name()}") as run:
        
        # Load and prepare data
        logger.info(f"Loading data from {dataset_path}")
        df = pd.read_csv(dataset_path)
        
        X = df.drop('target', axis=1)
        y = df['target']
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Train model
        logger.info("Training model...")
        model = RandomForestClassifier(
            n_estimators=hyperparameters.get('n_estimators', 100),
            max_depth=hyperparameters.get('max_depth', 10),
            random_state=42
        )
        model.fit(X_train, y_train)
        
        # Evaluate model
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted')
        recall = recall_score(y_test, y_pred, average='weighted')
        
        logger.info(f"Model metrics - Accuracy: {accuracy:.4f}, Precision: {precision:.4f}, Recall: {recall:.4f}")
        
        # Log metrics to Vertex AI Experiments
        # These are automatically tracked and compared across runs
        run.log_metrics({
            "accuracy": accuracy,
            "precision": precision,
            "recall": recall,
            "test_samples": len(X_test)
        })
        
        # Log hyperparameters for experiment comparison
        run.log_params(hyperparameters)
        
        # Save model artifacts
        model_file = "model.pkl"
        with open(model_file, 'wb') as f:
            pickle.dump(model, f)
        
        # Output metrics for pipeline decisions
        metrics.log_metric("accuracy", accuracy)
        metrics.log_metric("precision", precision)
        metrics.log_metric("recall", recall)
        
        # Upload model to Vertex AI Model Registry
        logger.info("Uploading model to Vertex AI Model Registry...")
        vertex_model = aiplatform.Model.upload(
            display_name=f"ml-model-{experiment_name}",
            artifact_uri=os.path.dirname(model_output_path.path),
            serving_container_image_uri="us-docker.pkg.dev/vertex-ai/prediction/sklearn-cpu.1-0:latest",
            description=f"Model trained with accuracy {accuracy:.4f}",
            labels={
                "experiment": experiment_name,
                "accuracy": str(int(accuracy * 100)),
                "framework": "sklearn"
            }
        )
        
        model_uri = vertex_model.resource_name
        logger.info(f"Model uploaded: {model_uri}")
    
    # Return outputs
    from collections import namedtuple
    outputs = namedtuple('Outputs', ['model_uri', 'accuracy'])
    return outputs(model_uri, accuracy)


@component(
    base_image=BASE_IMAGE,
    packages_to_install=["google-cloud-aiplatform==1.38.0"]
)
def validate_model(
    model_uri: str,
    accuracy: float,
    accuracy_threshold: float = 0.85
) -> bool:
    """
    Validate model meets deployment criteria
    
    Args:
        model_uri: URI of trained model
        accuracy: Model accuracy score
        accuracy_threshold: Minimum acceptable accuracy
        
    Returns:
        True if model passes validation
    """
    import logging
    
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    logger.info(f"Validating model {model_uri}")
    logger.info(f"Accuracy: {accuracy:.4f}, Threshold: {accuracy_threshold}")
    
    if accuracy >= accuracy_threshold:
        logger.info("✅ Model validation passed")
        return True
    else:
        logger.warning(f"❌ Model validation failed: {accuracy:.4f} < {accuracy_threshold}")
        return False


@component(
    base_image=BASE_IMAGE,
    packages_to_install=["google-cloud-aiplatform==1.38.0"]
)
def notify_completion(
    model_uri: str,
    accuracy: float,
    deployed: bool,
    notification_email: str
):
    """
    Send pipeline completion notification
    
    Args:
        model_uri: URI of trained model
        accuracy: Model accuracy
        deployed: Whether model was deployed
        notification_email: Email for notifications
    """
    import logging
    from datetime import datetime
    
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    status = "DEPLOYED" if deployed else "TRAINED (not deployed)"
    timestamp = datetime.now().isoformat()
    
    message = f"""
    ML Pipeline Completed
    
    Timestamp: {timestamp}
    Model URI: {model_uri}
    Accuracy: {accuracy:.4f}
    Status: {status}
    
    {'Model deployed to production endpoint.' if deployed else 'Model did not meet deployment criteria.'}
    """
    
    logger.info(message)
    
    # In production, integrate with:
    # - SendGrid / Cloud Tasks for email
    # - Slack webhook for team notifications
    # - PagerDuty for on-call alerts
    # - Cloud Monitoring for metrics


# Pipeline composition with Vertex AI Pipeline components
@pipeline(
    name="vertex-ai-ml-pipeline",
    description="ML training pipeline with experiment tracking and conditional deployment"
)
def ml_training_pipeline(
    project: str = "your-project-id",
    region: str = "us-central1",
    dataset_path: str = "gs://your-bucket/data/training_data.csv",
    experiment_name: str = "ml-experiment",
    n_estimators: int = 100,
    max_depth: int = 10,
    accuracy_threshold: float = 0.85,
    deploy_model: bool = True,
    notification_email: str = "ml-team@example.com"
):
    """
    Complete ML training pipeline with conditional deployment
    
    Args:
        project: GCP project ID
        region: GCP region
        dataset_path: GCS path to training data
        experiment_name: Vertex AI Experiment name
        n_estimators: Random Forest n_estimators parameter
        max_depth: Random Forest max_depth parameter
        accuracy_threshold: Minimum accuracy for deployment
        deploy_model: Whether to deploy if validation passes
        notification_email: Email for notifications
    """
    
    # Prepare hyperparameters
    hyperparameters = {
        "n_estimators": n_estimators,
        "max_depth": max_depth
    }
    
    # Task 1: Train model with experiment tracking
    train_task = train_model(
        dataset_path=dataset_path,
        project_id=project,
        experiment_name=experiment_name,
        hyperparameters=hyperparameters
    )
    
    # Task 2: Validate model performance
    validation_task = validate_model(
        model_uri=train_task.outputs["model_uri"],
        accuracy=train_task.outputs["accuracy"],
        accuracy_threshold=accuracy_threshold
    )
    
    # Conditional deployment based on validation
    with dsl.Condition(
        validation_task.output == True,
        name="high_accuracy_condition"
    ):
        # Task 3: Create endpoint
        endpoint_task = EndpointCreateOp(
            project=project,
            location=region,
            display_name=f"ml-model-endpoint-{experiment_name}"
        )
        
        # Task 4: Deploy model to endpoint
        with dsl.Condition(deploy_model == True, name="deploy_condition"):
            deploy_task = ModelDeployOp(
                project=project,
                location=region,
                model=train_task.outputs["model_uri"],
                endpoint=endpoint_task.outputs["endpoint"],
                deployed_model_display_name=f"deployed-{experiment_name}",
                traffic_percentage=100,
                machine_type="n1-standard-2",
                min_replica_count=1,
                max_replica_count=3
            )
            
            # Task 5: Notify deployment success
            notify_completion(
                model_uri=train_task.outputs["model_uri"],
                accuracy=train_task.outputs["accuracy"],
                deployed=True,
                notification_email=notification_email
            ).after(deploy_task)
    
    # Notify if not deployed (validation failed or deploy_model=False)
    with dsl.Condition(
        validation_task.output == False,
        name="low_accuracy_condition"
    ):
        notify_completion(
            model_uri=train_task.outputs["model_uri"],
            accuracy=train_task.outputs["accuracy"],
            deployed=False,
            notification_email=notification_email
        )


"""
PRODUCTION CONSIDERATIONS:

1. Component Reusability:
   - Store components in a shared registry
   - Version components independently
   - Create component libraries for common operations

2. Experiment Tracking:
   - Compare runs in Vertex AI Experiments UI
   - Track hyperparameter sweep results
   - Maintain model lineage and provenance

3. Model Deployment:
   - Implement A/B testing with traffic splitting
   - Add model monitoring and drift detection
   - Set up automated retraining triggers

4. Cost Optimization:
   - Use preemptible VMs for training components
   - Implement autoscaling for endpoints
   - Clean up old experiment runs and models

5. Security:
   - Use Workload Identity for service accounts
   - Encrypt data at rest and in transit
   - Implement least-privilege IAM policies

USAGE:

1. Compile the pipeline:
   ```python
   from kfp import compiler
   
   compiler.Compiler().compile(
       pipeline_func=ml_training_pipeline,
       package_path='pipeline.json'
   )
   ```

2. Run the pipeline:
   ```python
   from google.cloud import aiplatform
   
   aiplatform.init(project='your-project', location='us-central1')
   
   job = aiplatform.PipelineJob(
       display_name='ml-training-pipeline',
       template_path='pipeline.json',
       parameter_values={
           'project': 'your-project-id',
           'dataset_path': 'gs://your-bucket/data/training_data.csv',
           'experiment_name': 'my-experiment',
           'n_estimators': 150,
           'max_depth': 15,
       }
   )
   
   job.run(sync=True)
   ```

3. View results:
   - Pipeline runs: Cloud Console > Vertex AI > Pipelines
   - Experiments: Cloud Console > Vertex AI > Experiments
   - Models: Cloud Console > Vertex AI > Model Registry
"""
