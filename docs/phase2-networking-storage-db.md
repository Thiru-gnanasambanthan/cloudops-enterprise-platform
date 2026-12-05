# Phase 2: Custom VPC Networking, S3 Storage & Private Cloud Database

## 1. Custom VPC Architecture (`ap-southeast-2`)
- **VPC:** `cloudops-vpc` (`10.0.0.0/16`)
- **Subnets:** 2 Public Subnets (web/app tiers) + 2 Private Subnets (isolated databases) across 2 Availability Zones (`ap-southeast-2a`, `ap-southeast-2b`)
- **Routing:** Public Route Table routes `0.0.0.0/0` to `cloudops-igw` (Internet Gateway); Private Route Tables have no direct internet route.

## 2. Application-to-Database Security (Security Group Chaining)
- **`cloudops-app-sg`:** Allows inbound HTTP (80) and SSH (22) for the application layer.
- **`cloudops-db-sg`:** Allows inbound PostgreSQL (5432) **only from `cloudops-app-sg`**—blocking all direct public internet access.

## 3. Object Storage & Lifecycle Automation
- **Amazon S3:** Private bucket (Block Public Access enabled, SSE-S3 encryption at rest).
- **Lifecycle Rule (`archive-old-data-to-glacier`):** Standard (Day 0) → Standard-IA (Day 30) → S3 Glacier (Day 90) → Auto-Expire (Day 365). See [`s3-lifecycle-policy.json`](./s3-lifecycle-policy.json).

## 4. Private Cloud Database
- **Amazon RDS (PostgreSQL):** `cloudops-postgres-db` deployed in `cloudops-private-db-subnets` with **Public access = No** and attached to `cloudops-db-sg`.

## Screenshots
- **VPC Resource Map:** `../screenshots/phase2-vpc-map.png`
- **S3 Lifecycle Policy:** `../screenshots/phase2-s3-lifecycle.png`
- **Private RDS Connectivity:** `../screenshots/phase2-rds-private.png`
