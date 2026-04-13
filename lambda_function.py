import json
import boto3

# Create S3 client
s3 = boto3.client('s3')

def lambda_handler(event, context):
    try:
        # 🔹 Replace with your bucket and file name
        bucket_name = "secure-exam-paper-bucket"
        object_key = "math_exam.pdf"

        # Generate pre-signed URL (valid for 1 hour)
        url = s3.generate_presigned_url(
            'get_object',
            Params={
                'Bucket': bucket_name,
                'Key': object_key
            },
            ExpiresIn=3600  # seconds (1 hour)
        )

        # Return response
        return {
            "statusCode": 200,
            "exam_link": url
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "error": str(e)
        }
