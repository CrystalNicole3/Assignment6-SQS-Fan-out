
from aws_cdk import (
    Stack,
    Duration,
    RemovalPolicy,
    aws_s3 as s3,
    aws_lambda as _lambda,
    aws_lambda_event_sources as eventsources,
)
from constructs import Construct

class ImageProcessingAppStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Buckets
        input_bucket = s3.Bucket(
            self,
            "InputImagesBucket",
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True
        )

        output_bucket = s3.Bucket(
            self,
            "OutputImagesBucket",
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True
        )

        # Lambda function
        thumbnail_lambda = _lambda.Function(
            self,
            "ThumbnailFunction",
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler="thumbnail.handler",
            code=_lambda.Code.from_asset("lambda"),
            timeout=Duration.seconds(30),
            environment={
                "OUTPUT_BUCKET": output_bucket.bucket_name
            }
        )

        # Permissions
        input_bucket.grant_read(thumbnail_lambda)
        output_bucket.grant_write(thumbnail_lambda)

        # S3 Event Source
        thumbnail_lambda.add_event_source(
            eventsources.S3EventSource(
                input_bucket,
                events=[s3.EventType.OBJECT_CREATED]
            )
        )


