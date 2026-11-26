# Week 17 · Day 3 (Wednesday) — Terraform the whole stack

**Goal:** Describe every AWS resource of the copilot as code.

> 💲 **Cost warning:** Running stack for a week of testing: usually under $1 plus model tokens. Budget alarm at $5.

## Steps

1. In `infra/`, write Terraform for: ECR repo (+ lifecycle), S3 bucket (private, versioned), DynamoDB tables, SSM parameters (values set outside Terraform), Lambda (package_type = Image, memory 1024 MB, timeout 60 s, env vars), its IAM role (read S3 index prefix, read SSM path, write DynamoDB, invoke one Bedrock model), API Gateway HTTP API + route + integration + stage with throttling, CloudWatch log group with 14-day retention, metric filter + alarm + SNS, and an AWS Budget.

2. Tag everything with `project = brightline-copilot` using `default_tags` in the provider block.

3. `terraform plan` → review every IAM permission → `terraform apply`.

4. Call `/health` and one `/chat` request with a valid JWT.

## Check that it works

```bash
curl -s $(terraform output -raw api_url)/health
```

**Expected result:** `{"status":"ok"}` from AWS.

**Done when:** The full stack is created by Terraform and the API answers in AWS.

[← Back to week 17](../README.md)
