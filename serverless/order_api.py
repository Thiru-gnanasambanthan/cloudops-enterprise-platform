import json
import uuid
from datetime import datetime, timezone
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("cloudops-orders")

def lambda_handler(event, context):
    method = event.get("requestContext", {}).get("http", {}).get("method", "GET")
    headers = {
        "Content-Type": "application/json",
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type"
    }

    if method == "OPTIONS":
        return {"statusCode": 200, "headers": headers, "body": ""}

    if method == "POST":
        body = json.loads(event.get("body") or "{}")
        item = {
            "orderId": str(uuid.uuid4())[:8],
            "item": body.get("item", "Cloud Server"),
            "status": "CREATED",
            "createdAt": datetime.now(timezone.utc).isoformat()
        }
        table.put_item(Item=item)
        return {"statusCode": 201, "headers": headers, "body": json.dumps({"message": "Order created", "order": item})}

    response = table.scan()
    return {"statusCode": 200, "headers": headers, "body": json.dumps({"orders": response.get("Items", [])})}
