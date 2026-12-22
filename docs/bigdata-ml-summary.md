# Phase 7: Big Data, Real-Time Streaming & ML Pipeline Summary

## 1. Live Pipeline Architecture (`ap-southeast-2`)
`Real-Time Producer (Python)` → `Amazon SQS (cloudops-order-stream-queue)` → `Automated ML Inference Consumer` → `Amazon S3 Data Lake (analytics/orders_enriched.jsonl)` → `SQL Analytics Warehouse`

- **Ingestion (`data-ml/stream_producer.py`):** Streams live simulated cloud order events (`orderId`, `item`, `amount`, `latency_ms`, `timestamp`) into AWS SQS.
- **Automated ML Inference (`data-ml/stream_ml_consumer.py`):** Consumes live events, scores each order with a logistic-style priority/anomaly model (`HIGH_PRIORITY_ALERT` vs. `NORMAL` with confidence score), and writes enriched JSONL records to S3.
- **Data Lake & SQL Analytics:** Stores enriched records in S3 (triggering the Phase 3 `cloudops-s3-trigger` Lambda) and runs SQL aggregations (`COUNT`, `AVG`, `SUM` grouped by ML prediction).

## 2. Production Enterprise Scaling Map (AWS Free Plan SCP Note)
During testing on the AWS Free Plan, an organization-level **Service Control Policy (SCP)** restricted cluster-billed services (`kinesis:CreateStream`, EMR, Redshift, SageMaker). The pipeline was engineered with Always-Free AWS equivalents and maps 1-to-1 to enterprise scale:
- **Streaming:** Amazon SQS → **Amazon Kinesis Data Streams**
- **Big Data Processing:** Python batch/stream consumer → **Amazon EMR (Apache Spark)**
- **Data Warehouse:** SQLite/Athena SQL over S3 → **Amazon Redshift**
- **ML Serving:** Automated Python inference scorer → **Amazon SageMaker Real-Time Endpoint**

## Proof
![phase7-streaming-ml-analytics.png](../screenshots/phase7-streaming-ml-analytics.png)
