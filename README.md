# CloudOps Enterprise Platform

An end-to-end, cloud-native infrastructure, DevOps automation, security, monitoring, and deployment ecosystem built on **AWS (`ap-southeast-2`)**.

![CloudOps CI/CD](https://github.com/Thiru-gnanasambanthan/cloudops-enterprise-platform/actions/workflows/ci-cd.yml/badge.svg)

## Live Deployments
- **Serverless Web Portal (GitHub Pages + AWS API Gateway + Lambda + DynamoDB):** https://thiru-gnanasambanthan.github.io/cloudops-enterprise-platform/
- **No-Code Cloud App (OutSystems + AWS API Gateway):** https://personal-yfamgcsm.outsystemscloud.com/CloudOpsPortal/OrdersDashboard
## System Architecture

```mermaid
flowchart LR
    U["Users"] --> GP["GitHub Pages Portal"]
    U --> OS["OutSystems No-Code App"]
    GP --> APIGW["Amazon API Gateway (HTTPS)"]
    OS --> APIGW
    APIGW --> L1["AWS Lambda (cloudops-order-api)"]
    L1 --> DDB["Amazon DynamoDB (cloudops-orders)"]

    U --> ING["Kubernetes Traefik Ingress (EC2 k3s)"]
    ING --> US["user-service (2 Replicas)"]
    ING --> ORD["order-service (2 Replicas)"]

    PROD["Python Stream Producer"] --> SQS["Amazon SQS"]
    SQS --> ML["ML Inference Consumer"]
    ML --> S3["Amazon S3 Data Lake"]
    S3 --> L2["AWS Lambda (cloudops-s3-trigger)"]
    L2 --> CW["CloudWatch & SNS Alerts"]

    GH["GitHub Push (main)"] --> GA["GitHub Actions (Tests + Terraform + Trivy Scan)"]
    GA --> ECR["Amazon ECR"]
```

## Final Capstone Deliverables
| # | Deliverable | Location |
| :--- | :--- | :--- |
| 1 | **Full Cloud Architecture Document** | [docs/architecture-document.md](./docs/architecture-document.md) |
| 2 | **IaC Scripts (Terraform)** | [terraform/README.md](./terraform/README.md) |
| 3 | **CI/CD Pipeline Files (GitHub Actions)** | [.github/workflows/ci-cd.yml](./.github/workflows/ci-cd.yml) |
| 4 | **Docker Images & Kubernetes Manifests** | [services/](./services/) & [k8s/](./k8s/) |
| 5 | **Monitoring Dashboard & Alert Screenshots** | [docs/phase4-security-monitoring.md](./docs/phase4-security-monitoring.md) |
| 6 | **Deployed Cloud Apps (URLs + Screenshots)** | [docs/phase3-serverless-microservices.md](./docs/phase3-serverless-microservices.md) & [phase8-nocode-app.png](./screenshots/phase8-nocode-app.png) |
| 7 | **Big Data + ML Pipeline Summary** | [docs/bigdata-ml-summary.md](./docs/bigdata-ml-summary.md) |

## Project Progress
- [x] Phase 0: AWS Account Security, Billing Alerts & GitHub Setup
- [x] Phase 1: Virtual Server (EC2) & Docker Basics
- [x] Phase 2: Custom VPC Networking, S3 Lifecycle & Cloud Database
- [x] Phase 3: Serverless (Lambda + API Gateway) & Kubernetes Microservices
- [x] Phase 4: IAM Least Privilege, Encryption & CloudWatch Monitoring
- [x] Phase 5: Infrastructure as Code (Terraform)
- [x] Phase 6: Automated CI/CD Pipeline (GitHub Actions + Amazon ECR)
- [x] Phase 7: Big Data, Real-Time Streaming & ML Inference
- [x] Phase 8: No-Code App Integration (OutSystems) & Final Architecture Documentation

## Tech Stack
- **Cloud:** AWS (EC2, VPC, S3, RDS PostgreSQL, DynamoDB, Lambda, API Gateway, IAM, CloudWatch, SNS, ECR, SQS)
- **Containers & Orchestration:** Docker, Kubernetes (`k3s` + Traefik Ingress)
- **Infrastructure as Code:** Terraform (16 modular AWS resources)
- **No-Code Frontend:** OutSystems Reactive Web App
- **CI/CD & DevSecOps:** GitHub Actions (Unit Tests, Terraform Validate, Docker Integration Test, Trivy CVE Scan, Amazon ECR Push)