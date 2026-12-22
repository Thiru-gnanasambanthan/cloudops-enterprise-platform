# Phase 3: Serverless Architecture & Kubernetes Microservices

## 1. Serverless API & Event-Driven Workflows (`ap-southeast-2`)
- **API Backend (`serverless/order_api.py`):** Python 3.12 AWS Lambda Event Function connected to **Amazon API Gateway (HTTP API with CORS)** and **Amazon DynamoDB (`cloudops-orders`)** supporting `GET` and `POST`.
- **Storage Trigger (`serverless/s3_trigger.py`):** Event-driven Lambda function automatically invoked by S3 `ObjectCreated` uploads, logging file metadata to CloudWatch Logs.
- **Serverless Web Portal (`serverless/index.html`):** Frontend connected directly to the live API Gateway HTTPS endpoint.

## 2. Containerized Microservices on Kubernetes (`k3s`)
- **Services:** `user-service` (port `5001`) and `order-service` (port `5002`) packaged with `python:3.12-alpine` Dockerfiles.
- **Orchestration (`k8s/microservices.yaml` & `k8s/ingress.yaml`):** Deployed 2 replicas of each service behind ClusterIP Services and a **Traefik Ingress** routing `/users` and `/orders` on Port 80.

## Screenshots
![phase3-serverless-api.png](../screenshots/phase3-serverless-api.png)

![phase3-s3-trigger.png](../screenshots/phase3-s3-trigger.png)

![phase3-k8s-microservices.png](../screenshots/phase3-k8s-microservices.png)

![phase3-serverless-webapp.png](../screenshots/phase3-serverless-webapp.png)
