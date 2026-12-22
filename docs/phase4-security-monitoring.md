# Phase 4: Cloud Security, IAM, Encryption & Monitoring

## 1. IAM Least Privilege & Permission Boundaries
- Replaced broad `PowerUserRole` on `cloudops-order-api` with dedicated role `cloudops-order-api-least-priv-role`.
- Attached custom least-privilege policy [`lambda-dynamodb-least-privilege.json`](../security/lambda-dynamodb-least-privilege.json) granting only `dynamodb:PutItem` and `dynamodb:Scan` on `cloudops-orders`.
- Applied an IAM **Permission Boundary** (`PowerUserAccess`) to prevent privilege escalation.
- Root account protected with **MFA**; daily operations performed via an IAM user.

## 2. Encryption (At Rest & In Transit)
- **At Rest:** S3 SSE-S3 encryption, DynamoDB AWS-owned KMS encryption, and RDS encrypted storage.
- **In Transit:** HTTPS (TLS) enforced on Amazon API Gateway endpoints.

## 3. Monitoring & Alerting
- **CloudWatch Dashboard:** `CloudOps-Monitoring-Dashboard` tracking Lambda (`Invocations`, `Duration`, `Errors`), API Gateway (`Count`, `4xx`, `5xx`), and DynamoDB capacity metrics.
- **Automated Alerting:** `CloudOps-Lambda-Error-Alarm` triggers an SNS email (`CloudOps-Alerts-Topic`) whenever Lambda errors >= 1, alongside AWS Billing Budget alerts configured in Phase 0.

## Screenshots
![phase4-iam-least-privilege.png](../screenshots/phase4-iam-least-privilege.png)

![phase4-cloudwatch-dashboard.png](../screenshots/phase4-cloudwatch-dashboard.png)

![phase4-cloudwatch-alarm.png](../screenshots/phase4-cloudwatch-alarm.png)

