# Hybrid Architecture Examples

This directory contains examples of hybrid architectures combining Cloud Composer and Vertex AI Pipelines.

## Patterns

- **Composer → Vertex AI**: Composer DAG triggers Vertex AI Pipeline
- **Vertex AI → Composer**: Vertex AI Pipeline signals Composer via Pub/Sub
- **Event-driven**: Pub/Sub integration for asynchronous communication

## Use Cases

- Orchestrate complex workflows with Composer
- Offload ML workloads to Vertex AI Pipelines
- Event-driven ML pipelines
- Multi-stage data processing
