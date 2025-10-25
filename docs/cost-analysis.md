# Cost Analysis: Cloud Composer vs Vertex AI Pipelines

## Cloud Composer Costs

- **Environment**: $0.32/hour (n1-standard-4)
- **Storage**: $0.020/GB/month
- **Compute**: GKE cluster costs

### Monthly Estimate (24/7 operation)

- Environment: ~$230/month
- Storage: ~$5/month
- **Total: ~$235/month**

## Vertex AI Pipelines Costs

- **Per-run cost**: $0.03 per run
- **Compute**: Pay-per-use (GCE instances)
- **Storage**: $0.020/GB/month

### Monthly Estimate (100 runs/month)

- Pipeline runs: $3/month
- Compute (variable): $50-200/month
- Storage: ~$5/month
- **Total: $58-208/month**

## Hybrid Approach

Combines benefits of both with optimized costs:

- Composer for orchestration: $230/month
- Vertex AI for ML workloads: $50-100/month
- **Total: $280-330/month**

## Recommendations

- **Low frequency, ML-heavy**: Use Vertex AI Pipelines
- **Always-on orchestration**: Use Cloud Composer
- **Complex ML workflows**: Use Hybrid approach
