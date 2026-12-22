# CloudOps Enterprise Platform — Full Cloud Architecture Document

- **Cloud Region:** AWS Asia Pacific (Sydney) `ap-southeast-2`
- **Live Serverless Web Portal:** https://thiru-gnanasambanthan.github.io/cloudops-enterprise-platform/
- **Live OutSystems No-Code App:** https://personal-yfamgcsm.outsystemscloud.com/CloudOpsPortal/OrdersDashboard

## 1. System Design Overview
The CloudOps Enterprise Platform integrates IaaS, custom VPC networking, serverless APIs, containerized microservices on Kubernetes, Terraform Infrastructure as Code, automated CI/CD (GitHub Actions + Amazon ECR), CloudWatch monitoring, real-time SQS + ML streaming analytics, and an OutSystems No-Code frontend.

Architecture Flow:
- Users -> GitHub Pages Serverless Portal / OutSystems CloudOpsPortal -> Amazon API Gateway (HTTPS) -> AWS Lambda (cloudops-order-api) -> Amazon DynamoDB (cloudops-orders)
- Amazon S3 (Data Lake + Glacier Lifecycle) -> AWS Lambda (cloudops-s3-trigger) -> Amazon CloudWatch Logs
- Users -> Kubernetes Traefik Ingress (EC2 k3s) -> user-service (2 Replicas) & order-service (2 Replicas)
- GitHub Push -> GitHub Actions (Unit Tests + Terraform Validate + Docker Integration Test) -> Amazon ECR (cloudops-user-service)

## 2. Virtual Machine (VM) Setup
- **Instance:** `cloudops-web-vm` (`t3.micro`, Ubuntu Server 24.04 LTS) in `ap-southeast-2`.
- **Phase 1 (IaaS vs. Docker):** Deployed Nginx directly on Ubuntu (Port 80), then replaced it with a ~40 MB `nginx:alpine` Docker container. See `docs/vm-vs-docker.md`.
- **Phase 3 (Kubernetes Host):** Added a 2 GB Linux swap file for 1 GB Free Tier stability and installed lightweight Kubernetes (`k3s`) with Traefik Ingress.

## 3. Custom VPC Layout
- **VPC:** `cloudops-vpc` (`10.0.0.0/16`) across 2 Availability Zones (`ap-southeast-2a`, `ap-southeast-2b`).
- **Public Subnets (2):** Routed via `cloudops-igw` (Internet Gateway) for web/application workloads.
- **Private Subnets (2):** Isolated with no direct internet route; hosts `cloudops-postgres-db` (Amazon RDS PostgreSQL, Public Access = No).
- **Terraform IaC (`terraform/`):** Automates 16 AWS resources across VPC, S3, EC2, and Lambda.

![phase2-vpc-map.png](../screenshots/phase2-vpc-map.png)
## 4. Microservices Architecture
- **Services (`services/`):** `user-service` (Python 3.12 Alpine, Port 5001, unit-tested via `test_app.py`) and `order-service` (Python 3.12 Alpine, Port 5002).
- **Kubernetes (`k8s/`):** `microservices.yaml` runs 2 replicas per service behind ClusterIP Services; `ingress.yaml` routes `/users` and `/orders` on Port 80.
- **CI/CD (`.github/workflows/ci-cd.yml`):** Automatically runs unit tests, Python checks, `terraform validate`, Docker build + live container HTTP test, and pushes verified images to Amazon ECR.

## 5. Data Flow Pipeline
Python Stream Producer -> Amazon SQS (`cloudops-order-stream-queue`) -> Automated ML Inference Consumer (Priority & Anomaly Scorer) -> Amazon S3 Data Lake (`analytics/orders_enriched.jsonl`) -> S3 Lambda Trigger & SQL Data Warehouse Analytics (`COUNT`, `AVG`, `SUM`).

## 6. Security Model
- **IAM Least Privilege & Boundaries:** Root MFA enabled; programmatic CLI/CI isolated to a dedicated IAM user; `cloudops-order-api` locked down to `cloudops-order-api-least-priv-role` (allowing only `dynamodb:PutItem` and `dynamodb:Scan` on `cloudops-orders`) capped by an IAM Permission Boundary (`PowerUserAccess`). See `security/lambda-dynamodb-least-privilege.json`.
- **Network Security:** Security Group Chaining (`cloudops-db-sg` allows Port 5432 only from `cloudops-app-sg`); S3 Block Public Access enabled.
- **Encryption:** At rest (S3 SSE-S3, DynamoDB AWS-owned KMS, RDS encryption) and in transit (HTTPS/TLS on API Gateway, GitHub Pages, and OutSystems).
- **Monitoring & Secrets:** CloudWatch Dashboard (`CloudOps-Monitoring-Dashboard`), SNS email alert (`CloudOps-Lambda-Error-Alarm`), AWS Budget alerts, GitHub Encrypted Secrets, and `.gitignore` blocking `.pem` and `.tfstate` files.

## 7. No-Code Integration Proof
![phase8-nocode-app.png](../screenshots/phase8-nocode-app.png)