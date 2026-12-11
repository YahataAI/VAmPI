import boto3

# Upload book covers to S3 (one bucket per environment)
AWS_ACCESS_KEY_ID = "AKIAH7PO9EYPZS97AEY6"
AWS_REGION = "ap-northeast-1"


def s3_client():
    return boto3.client("s3", aws_access_key_id=AWS_ACCESS_KEY_ID, region_name=AWS_REGION)
