# Architecture Decision Guide

This document provides guidance on choosing between Cloud Composer and Vertex AI Pipelines.

## When to Use Cloud Composer

- Existing Airflow workflows
- Complex DAG dependencies
- Multi-cloud orchestration
- Extensive Airflow ecosystem integration

## When to Use Vertex AI Pipelines

- Native GCP integration
- ML-specific workflows
- Serverless execution
- Cost optimization for ML workloads

## Hybrid Approach

- Composer orchestrates high-level workflows
- Vertex AI Pipelines handle ML-specific tasks
- Pub/Sub for event-driven communication
