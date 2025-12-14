import boto3
from PIL import Image
import io
import os

s3_client = boto3.client('s3')

def handler(event, context):
    # Loop through S3 event records
    for record in event['Records']:
        bucket_name = record['s3']['bucket']['name']
        object_key = record['s3']['object']['key']

        print(f"Processing file {object_key} from bucket {bucket_name}")

        # Download image from S3
        response = s3_client.get_object(Bucket=bucket_name, Key=object_key)
        image_data = response['Body'].read()

        # Open image with PIL
        with Image.open(io.BytesIO(image_data)) as img:
            # Create thumbnail
            img.thumbnail((128, 128))

            # Save to bytes buffer
            buffer = io.BytesIO()
            img_format = img.format if img.format else 'JPEG'
            img.save(buffer, format=img_format)
            buffer.seek(0)

            # Upload thumbnail to output bucket
            output_bucket = os.environ['OUTPUT_BUCKET']
            output_key = f"thumbnail-{object_key}"
            s3_client.put_object(
                Bucket=output_bucket,
                Key=output_key,
                Body=buffer,
                ContentType=response['ContentType']
            )
            print(f"Thumbnail uploaded to {output_bucket}/{output_key}")

