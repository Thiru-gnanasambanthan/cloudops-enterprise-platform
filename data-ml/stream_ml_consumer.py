import json, sqlite3
import boto3

REGION = "ap-southeast-2"
S3_BUCKET = "cloudops-data-726305950597-ap-southeast-2-an"
sqs = boto3.client("sqs", region_name=REGION)
s3 = boto3.client("s3", region_name=REGION)
QUEUE_URL = sqs.get_queue_url(QueueName="cloudops-order-stream-queue")["QueueUrl"]

def predict_order_priority(amount, latency_ms):
    score = round(min(0.99, (amount / 2500.0) * 0.7 + (latency_ms / 500.0) * 0.3), 2)
    label = "HIGH_PRIORITY_ALERT" if score >= 0.65 else "NORMAL"
    return label, score

enriched = []
while len(enriched) < 10:
    msgs = sqs.receive_message(QueueUrl=QUEUE_URL, MaxNumberOfMessages=10, WaitTimeSeconds=2).get("Messages", [])
    if not msgs:
        break
    for m in msgs:
        event = json.loads(m["Body"])
        label, conf = predict_order_priority(event["amount"], event["latency_ms"])
        event["ml_prediction"] = label
        event["ml_confidence"] = conf
        enriched.append(event)
        print(f"[ML INFERENCE] {event['orderId']} | {event['item']} | ${event['amount']} -> {label} (conf={conf})")
        sqs.delete_message(QueueUrl=QUEUE_URL, ReceiptHandle=m["ReceiptHandle"])

# 1. Store enriched dataset in S3 Data Lake
jsonl_body = "\n".join(json.dumps(e) for e in enriched)
s3.put_object(Bucket=S3_BUCKET, Key="analytics/orders_enriched.jsonl", Body=jsonl_body.encode("utf-8"))
print(f"\n[S3 DATA LAKE] Uploaded {len(enriched)} ML-scored records to s3://{S3_BUCKET}/analytics/orders_enriched.jsonl")

# 2. Run SQL Data Warehouse Analytics on the S3 dataset
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE orders (orderId TEXT, item TEXT, amount REAL, latency_ms INT, ml_prediction TEXT, ml_confidence REAL)")
for e in enriched:
    cur.execute("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)",
                (e["orderId"], e["item"], e["amount"], e["latency_ms"], e["ml_prediction"], e["ml_confidence"]))

print("\n[DATA WAREHOUSE SQL SUMMARY BY ML PREDICTION]")
for row in cur.execute("SELECT ml_prediction, COUNT(*), ROUND(AVG(amount), 2), ROUND(SUM(amount), 2) FROM orders GROUP BY ml_prediction"):
    print(f"  {row[0]:20s} | Count: {row[1]} | Avg: ${row[2]} | Total: ${row[3]}")
