"""ML training pipeline for Vertex AI."""

from kfp import dsl
from kfp.v2 import compiler
from vertex_ai_pipelines.components.preprocessing_component import preprocess_data
from vertex_ai_pipelines.components.training_component import train_model
from vertex_ai_pipelines.components.evaluation_component import evaluate_model


@dsl.pipeline(
    name="ml-training-pipeline",
    description="Complete ML training pipeline",
)
def ml_training_pipeline(
    raw_data_path: str,
    test_data_path: str,
):
    """Define ML training pipeline."""
    # Preprocess data
    preprocess_task = preprocess_data(raw_data=raw_data_path)

    # Train model
    train_task = train_model(training_data=preprocess_task.outputs["processed_data"])

    # Evaluate model
    evaluate_task = evaluate_model(
        model=train_task.outputs["model"],
        test_data=test_data_path,
    )


if __name__ == "__main__":
    compiler.Compiler().compile(
        pipeline_func=ml_training_pipeline,
        package_path="ml_training_pipeline.yaml",
    )
