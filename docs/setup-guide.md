# GCP Setup Guide

## Prerequisites

- GCP Project with billing enabled
- gcloud CLI installed and configured
- Appropriate IAM permissions

## Enable Required APIs

```bash
gcloud services enable composer.googleapis.com
gcloud services enable aiplatform.googleapis.com
gcloud services enable storage-api.googleapis.com
gcloud services enable cloudscheduler.googleapis.com
```

## Create Cloud Composer Environment

```bash
gcloud composer environments create my-composer-env \
  --location us-central1 \
  --python-version 3 \
  --machine-type n1-standard-4
```

## Create Vertex AI Resources

```bash
gcloud ai models list
gcloud ai datasets list
```

## Service Account Setup

Create a service account with necessary permissions for both Composer and Vertex AI.
