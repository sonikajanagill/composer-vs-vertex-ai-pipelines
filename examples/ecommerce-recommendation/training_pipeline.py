"""E-commerce recommendation training pipeline for Vertex AI."""

from kfp import dsl
from kfp.v2 import compiler
from kfp.v2.dsl import component, Input, Output, Model


@component(
    base_image="python:3.10",
    packages_to_install=["pandas", "scikit-learn", "implicit"],
)
def train_recommendation_model(
    training_data: Input[dsl.Dataset],
    model: Output[Model],
):
    """Train collaborative filtering recommendation model."""
    import pandas as pd
    import pickle

    # Load training data
    df = pd.read_csv(training_data.path)

    # Train recommendation model (simplified)
    print(f"Training recommendation model with {len(df)} interactions...")

    # Save model
    with open(model.path, "wb") as f:
        pickle.dump({"model": "recommendation_model"}, f)


@dsl.pipeline(
    name="ecommerce-recommendation-pipeline",
    description="E-commerce recommendation system training",
)
def recommendation_pipeline(training_data_path: str):
    """Define recommendation pipeline."""
    train_task = train_recommendation_model(training_data=training_data_path)


if __name__ == "__main__":
    compiler.Compiler().compile(
        pipeline_func=recommendation_pipeline,
        package_path="recommendation_pipeline.yaml",
    )
