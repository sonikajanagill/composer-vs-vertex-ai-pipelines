# Troubleshooting Guide

## Common Issues

### Cloud Composer Issues

**Issue**: DAG not appearing in Composer

- Check DAG syntax with `airflow dags list`
- Verify file is in the dags/ folder
- Check Composer environment logs

**Issue**: Task failures

- Review task logs in Airflow UI
- Check service account permissions
- Verify GCP resource availability

### Vertex AI Pipelines Issues

**Issue**: Pipeline compilation fails

- Validate component definitions
- Check Python version compatibility
- Review error messages in logs

**Issue**: Pipeline run hangs

- Check compute resource availability
- Review component resource requests
- Check Pub/Sub connectivity

## Debugging Tips

1. Enable verbose logging
2. Use local testing before deployment
3. Monitor GCP resource quotas
4. Check IAM permissions
