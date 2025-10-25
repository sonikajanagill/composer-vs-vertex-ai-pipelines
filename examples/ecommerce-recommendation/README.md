# E-commerce Recommendation System

This example demonstrates a complete recommendation pipeline using Cloud Composer and Vertex AI.

## Architecture

1. **Data Collection**: Composer DAG collects user behavior data
2. **Data Processing**: Vertex AI Pipeline preprocesses data
3. **Model Training**: Vertex AI Pipeline trains recommendation model
4. **Deployment**: Model deployed to Vertex AI Endpoints
5. **Inference**: Real-time recommendations via API

## Files

- `data_pipeline_dag.py`: Composer DAG for data collection
- `training_pipeline.py`: Vertex AI Pipeline for training

## Setup

1. Configure GCP resources
2. Deploy DAG to Composer
3. Compile and submit Vertex AI Pipeline
4. Monitor execution in GCP Console
