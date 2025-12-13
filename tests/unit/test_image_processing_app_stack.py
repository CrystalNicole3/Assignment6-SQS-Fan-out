import aws_cdk as core
import aws_cdk.assertions as assertions

from image_processing_app.image_processing_app_stack import ImageProcessingAppStack

# example tests. To run these tests, uncomment this file along with the example
# resource in image_processing_app/image_processing_app_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = ImageProcessingAppStack(app, "image-processing-app")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
