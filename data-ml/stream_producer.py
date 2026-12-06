import json, random, time
from datetime import datetime, timezone
import boto3

REGION = "ap-southeast-2"
sqs = boto3.client("sqs", region_name=REGION)
QUEUE_URL = sqs.get_queue_url(QueueName="cloudops-order-stream-queue")["QueueUrl"]
ITEMS = ["EC2 Cluster", "S3 Archive", "K8s Enterprise", "AI Inference Node", "RDS Multi-AZ"]

print("Streaming 10 real-time order events to AWS SQS...")
for i in range(1, 11):
    event = {
        "orderId": f"STRM-{1000 + i}",
        "item": random.choice(ITEMS),
        "amount": round(random.uniform(25.0, 2500.0), 2),
        "latency_ms": random.randint(15, 450),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    res = sqs.send_message(QueueUrl=QUEUE_URL, MessageBody=json.dumps(event))
    print(f"[PRODUCED] {event['orderId']} | {event['item']} | ${event['amount']} -> MsgId: {res['MessageId'][:12]}...")
    time.sleep(0.2)
print("Done streaming!")
