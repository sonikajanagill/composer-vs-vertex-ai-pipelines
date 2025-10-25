"""Composer DAG that triggers Vertex AI Pipeline."""

from google.cloud import aiplatform
from airflow.models import BaseOperator
from airflow.utils.decorators import apply_defaults


class ComposerToVertexOperator(BaseOperator):
    """Operator to trigger Vertex AI Pipeline from Composer."""

    @apply_defaults
    def __init__(
        self,
        project_id: str,
        region: str,
        pipeline_spec_path: str,
        *args,
        **kwargs,
    ):
        super().__init__(*args, **kwargs)
        self.project_id = project_id
        self.region = region
        self.pipeline_spec_path = pipeline_spec_path

    def execute(self, context):
        """Execute the operator."""
        aiplatform.init(project=self.project_id, location=self.region)

        # Create pipeline job
        job = aiplatform.PipelineJob(
            display_name="composer-triggered-pipeline",
            template_path=self.pipeline_spec_path,
            pipeline_root="gs://your-bucket/pipeline-root",
        )

        # Submit job
        job.submit()
        print(f"Pipeline job submitted: {job.resource_name}")

        return job.resource_name
