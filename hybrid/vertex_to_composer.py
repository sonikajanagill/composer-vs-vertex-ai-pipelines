"""Vertex AI Pipeline component that signals Composer."""

from kfp.v2.dsl import component
from google.cloud import pubsub_v1


@component(
    base_image="python:3.10",
    packages_to_install=["google-cloud-pubsub"],
)
def signal_composer(
    project_id: str,
    topic_name: str,
    message: str,
):
    """Signal Composer via Pub/Sub."""
    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(project_id, topic_name)

    # Publish message
    future = publisher.publish(topic_path, message.encode("utf-8"))
    message_id = future.result()

    print(f"Message published: {message_id}")
