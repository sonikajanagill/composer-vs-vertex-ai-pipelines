# Architecture Decisions: Cloud Composer vs Vertex AI Pipelines for MLOps

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Google Cloud](https://img.shields.io/badge/Google%20Cloud-Vertex%20AI-4285F4?logo=google-cloud)](https://cloud.google.com/vertex-ai)

**Companion repository for the article:** [Architecture Decisions: Composer vs Vertex AI Pipelines](https://sonikajanagill.com/blog/composer-vs-vertex-ai-pipelines)

This repository provides production-ready code examples, decision frameworks, and implementation patterns for choosing between Cloud Composer and Vertex AI Pipelines for your MLOps workflows.

## Overview

Choosing the right orchestration tool is critical for MLOps success. This repository demonstrates:

- **Cloud Composer** patterns for macro-orchestration (data engineering + ML)
- **Vertex AI Pipelines** patterns for micro-orchestration (ML-native workflows)
- **Hybrid architectures** combining both tools effectively
- **Production-ready** code with error handling and best practices

## Who Should Use This Repository

- **ML Engineers** building production ML pipelines on Google Cloud
- **Data Engineers** orchestrating complex data workflows
- **Architects** making technology decisions for MLOps platforms
- **Teams** migrating from DIY orchestration to managed services

## Quick Start

### Prerequisites

```bash
# Required
- Google Cloud Project with billing enabled
- Python 3.8+
- gcloud CLI installed and configured

# Recommended  
- Terraform (for infrastructure deployment)
- Docker (for custom components)
```

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/composer-vs-vertex-ai-pipelines.git
cd composer-vs-vertex-ai-pipelines

# Install dependencies
pip install -r requirements.txt

# Set up Google Cloud authentication
gcloud auth application-default login
export PROJECT_ID="your-gcp-project-id"
export REGION="us-central1"
```

## Repository Structure

```
├── composer/              # Cloud Composer DAG examples
│   ├── dags/             # Production-ready DAGs
│   └── operators/        # Custom Airflow operators
├── vertex-ai-pipelines/  # Vertex AI Pipeline examples
│   ├── components/       # Reusable pipeline components
│   └── pipelines/        # Complete pipeline definitions
├── hybrid/               # Hybrid architecture patterns
├── examples/             # End-to-end case studies
├── terraform/            # Infrastructure as Code
└── docs/                 # Extended documentation
```

## Code Examples

### Cloud Composer: Enterprise ML Pipeline

**Use Case:** Complex data orchestration with ML training trigger

```python
# From: composer/dags/enterprise_ml_pipeline.py
# Orchestrates data extraction → validation → ML training

# Features:
- Multi-source data integration
- Data quality validation
- Compliance checks
- Vertex AI Pipeline trigger
```

**[View full code →](./composer/dags/enterprise_ml_pipeline.py)**

### Vertex AI Pipelines: ML Training Pipeline

**Use Case:** ML experimentation with experiment tracking and deployment

```python
# From: vertex-ai-pipelines/pipelines/ml_training_pipeline.py
# Complete ML lifecycle: training → evaluation → deployment

# Features:
- Reusable @component decorators
- Native Vertex AI Experiments integration
- Conditional deployment based on metrics
- Model Registry integration
```

**[View full code →](./vertex-ai-pipelines/pipelines/ml_training_pipeline.py)**

### Hybrid Architecture: Event-Driven Integration

**Use Case:** Composer orchestrates data, Vertex AI handles ML

```python
# From: hybrid/composer_to_vertex.py
# Demonstrates event-driven hand-off between services

# Features:
- Pub/Sub messaging
- Service boundary patterns
- Cost-optimized architecture
```

**[View full code →](./hybrid/composer_to_vertex.py)**

## Decision Framework

Use this framework to choose the right tool for your use case:

### Choose Cloud Composer When

- ✅ Data integration from multiple external systems is your primary challenge
- ✅ Your team has strong data engineering / Airflow background
- ✅ You need extensive business process orchestration
- ✅ Budget predictability is critical (fixed monthly costs)
- ✅ Workflow involves human-in-the-loop approval steps

### Choose Vertex AI Pipelines When

- ✅ ML experimentation and model comparison is your core need
- ✅ Your team is ML engineering focused
- ✅ Native Vertex AI integration (Experiments, Model Registry) is essential
- ✅ Pay-per-use cost model fits your workflow
- ✅ You want managed Kubeflow Pipelines without Kubernetes overhead

### Choose Hybrid Architecture When

- ✅ You have both data orchestration AND ML experimentation needs
- ✅ Clear service boundaries can be defined
- ✅ Cost optimization across different workflow types matters
- ✅ You want to leverage strengths of both tools

**[Read the full decision guide →](./docs/architecture-decision-guide.md)**

## Case Studies

### E-commerce Recommendation Engine

**Pattern:** Hybrid architecture  
**[View implementation →](./examples/ecommerce-recommendation/)**

- Composer: Nightly batch data processing
- Vertex AI: Model training and hyperparameter tuning
- Result: 40% faster experimentation, 60% cost reduction

### Financial Risk Assessment

**Pattern:** Composer-only  
**[View implementation →](./examples/financial-risk-assessment/)**

- Composer: End-to-end auditable workflow
- Result: Full compliance audit trail

## Running the Examples

### Deploy a Composer DAG

```bash
# Upload DAG to your Composer environment
./scripts/deploy_composer_dag.sh \
  --dag=composer/dags/enterprise_ml_pipeline.py \
  --environment=your-composer-env \
  --location=us-central1
```

### Run a Vertex AI Pipeline

```bash
# Compile and execute pipeline
python scripts/compile_pipeline.py \
  --pipeline=vertex-ai-pipelines/pipelines/ml_training_pipeline.py \
  --output=pipeline.json

python scripts/run_pipeline.sh \
  --pipeline=pipeline.json \
  --project=$PROJECT_ID \
  --region=$REGION
```

### Test Hybrid Integration

```bash
# Run integration test
python -m pytest tests/test_integration.py -v
```

## Infrastructure Deployment

**Coming Soon:** Terraform modules to deploy complete infrastructure

```bash
# One-command deployment (Phase 2)
cd terraform
terraform init
terraform apply -var-file=environments/dev.tfvars
```

## Cost Analysis

### Cloud Composer

- **Small environment:** ~$200-500/month
- **Medium environment:** ~$800-1,500/month
- **Predictable costs**, ideal for always-on workflows

### Vertex AI Pipelines

- **Per-pipeline run:** ~$0.03
- **Compute costs:** Variable based on machine types
- **Pay-per-use**, ideal for bursty experimentation

**[Detailed cost comparison →](./docs/cost-analysis.md)**

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

### Areas for Contribution

- Additional case study implementations
- More pipeline components
- Cost optimization patterns
- Documentation improvements
- Bug fixes and tests

## Additional Resources

### Documentation

- [Setup Guide](./docs/setup-guide.md) - GCP project configuration
- [Troubleshooting](./docs/troubleshooting.md) - Common issues and solutions
- [Architecture Guide](./docs/architecture-decision-guide.md) - Detailed decision framework

### Related Articles

- [Architecture Decisions: Composer vs Vertex AI Pipelines](https://sonikajanagill.com/blog/composer-vs-vertex-ai-pipelines)
- Coming Next: "Multi-Cloud Data Access: Workload Identity Federation Patterns"

### Google Cloud Documentation

- [Cloud Composer Documentation](https://cloud.google.com/composer/docs)
- [Vertex AI Pipelines Documentation](https://cloud.google.com/vertex-ai/docs/pipelines)
- [Kubeflow Pipelines SDK](https://www.kubeflow.org/docs/components/pipelines/)

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

## Author

Sonika Janagill

- Website: [sonikajanagill.com](https://sonikajanagill.com)
- LinkedIn: [@sonikaj](https://linkedin.com/in/sonikaj)
- Medium: [@sonika.janagill](https://medium.com/@sonika.janagill)

## Show Your Support

If you found this repository helpful:

- ⭐ Star this repository
- Report issues or request features
- Share with your network
- Write about how you used it

## Acknowledgments

- Google Cloud Vertex AI team for excellent documentation
- Cloud Composer community for Airflow best practices
- GDE community for feedback and inspiration

---

**Note:** This repository contains code examples for educational purposes. Always review and test thoroughly before using in production environments.
