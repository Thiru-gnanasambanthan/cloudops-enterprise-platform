# CloudOps Enterprise Platform

An end-to-end, cloud-native infrastructure, automation, and deployment ecosystem built on **AWS**.

## Tech Stack
- **Cloud:** AWS (EC2, VPC, S3, RDS/DynamoDB, Lambda, API Gateway, IAM, CloudWatch, ECR, CodePipeline, Kinesis, EMR, Redshift, SageMaker)
- **Containers & Orchestration:** Docker, Kubernetes
- **Infrastructure as Code:** Terraform
- **CI/CD:** GitHub Actions, AWS CodePipeline
- **No-Code Frontend:** Mendix / OutSystems

## Project Progress
- [x] Phase 0: AWS Account Security, Billing Alerts & GitHub Setup
- [x] Phase 1: Virtual Server (EC2) & Docker Basics
- [x] Phase 2: Custom VPC Networking, S3 Lifecycle & Cloud Database
- [x] Phase 3: Serverless (Lambda + API Gateway) & Kubernetes Microservices
- [ ] Phase 4: IAM Least Privilege, Encryption & CloudWatch Monitoring
- [ ] Phase 5: Infrastructure as Code (Terraform)
- [ ] Phase 6: Automated CI/CD Pipeline (GitHub Actions + CodePipeline)
- [ ] Phase 7: Big Data, Real-Time Streaming & ML Inference
- [ ] Phase 8: No-Code App Integration & Final Architecture Documentation

## Repository Structure
- `docs/` — Architecture document, comparisons, and diagrams
- `terraform/` — Infrastructure as Code modules
- `.github/workflows/` — Automated CI/CD pipelines
- `services/` — Microservices code, Dockerfiles, and tests
- `k8s/` — Kubernetes deployment manifests
- `serverless/` — AWS Lambda functions and API Gateway configs
- `data-ml/` — Streaming, Big Data, and ML scripts
- `security/` — Sanitized IAM policies
- `screenshots/` — Monitoring dashboards, alerts, and live app proof
