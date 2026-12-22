import json

def lambda_handler(event, context):
    records = event.get("Records", [])
    for record in records:
        s3_info = record.get("s3", {})
        bucket = s3_info.get("bucket", {}).get("name", "unknown-bucket")
        key = s3_info.get("object", {}).get("key", "unknown-key")
        size = s3_info.get("object", {}).get("size", 0)
        print(f"[S3 EVENT] New file uploaded: s3://{bucket}/{key} ({size} bytes)")
    return {"statusCode": 200, "body": json.dumps(f"Processed {len(records)} S3 event(s)")}