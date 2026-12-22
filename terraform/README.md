# Terraform Infrastructure as Code (`ap-southeast-2`)

Modular Terraform configuration provisioning 16 AWS resources across all four core cloud layers:
- **Network (`vpc.tf`):** Custom VPC (`10.10.0.0/16`), Public & Private Subnets, Internet Gateway, Route Table, and Security Group.
- **Storage (`s3.tf`):** Private S3 bucket with SSE-S3 encryption, Block Public Access, and 30/90/365-day Glacier archival lifecycle policy.
- **Compute (`ec2.tf`):** Ubuntu 24.04 LTS EC2 instance (`t3.micro`) dynamically querying the latest Canonical AMI.
- **Serverless (`lambda.tf`):** Auto-packaged Python 3.12 AWS Lambda function with dedicated IAM execution role.

## Usage
Run these commands inside the `terraform/` directory:
1. `terraform init`
2. `terraform plan`
3. `terraform apply`
4. `terraform destroy` (to tear down all 16 resources cleanly)

## Proof
![phase5-terraform-apply.png](../screenshots/phase5-terraform-apply.png)

![phase5-terraform-destroy.png](../screenshots/phase5-terraform-destroy.png)
