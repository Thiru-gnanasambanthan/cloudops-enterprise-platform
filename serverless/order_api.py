import json
import os
import uuid
from datetime import datetime, timezone
import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ.get("TABLE_NAME", "cloudops-orders"))

HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
}


def reply(status, body):
    return {"statusCode": status, "headers": HEADERS, "body": json.dumps(body)}


def lambda_handler(event, context):
    method = event.get("requestContext", {}).get("http", {}).get("method", "GET")

    if method == "OPTIONS":
        return {"statusCode": 200, "headers": HEADERS, "body": ""}

    if method == "POST":
        try:
            body = json.loads(event.get("body") or "{}")
        except json.JSONDecodeError:
            return reply(400, {"error": "Body must be valid JSON"})
        if not isinstance(body, dict):
            return reply(400, {"error": "Body must be a JSON object"})

        name = str(body.get("item", "")).strip()
        if not name or len(name) > 100:
            return reply(400, {"error": "item must be 1 to 100 characters"})

        item = {
            "orderId": str(uuid.uuid4())[:8],
            "item": name,
            "status": "CREATED",
            "createdAt": datetime.now(timezone.utc).isoformat(),
        }
        try:
            table.put_item(Item=item)
        except ClientError as exc:
            print(f"[ERROR] DynamoDB PutItem failed: {exc}")
            return reply(500, {"error": "Failed to save order"})
        return reply(201, {"message": "Order created", "order": item})

    try:
        response = table.scan()
    except ClientError as exc:
        print(f"[ERROR] DynamoDB Scan failed: {exc}")
        return reply(500, {"error": "Failed to fetch orders"})
    return reply(200, {"orders": response.get("Items", [])})