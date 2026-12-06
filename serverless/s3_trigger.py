import json

def lambda_handler(event, context):
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]
        size = record["s3"]["object"].get("size", 0)
        print(f"[S3 EVENT] New file uploaded: s3://{bucket}/{key} ({size} bytes)")
    return {"statusCode": 200, "body": json.dumps("Processed S3 upload")}
