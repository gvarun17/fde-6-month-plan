# Week 23 — Capstone 4: deploy the copilot to AWS

**Phase:** Phase 4 — Cloud and production delivery (weeks 19–23)  
**Dates:** Mon 03 May 2027 to Sun 09 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

An FDE's work is not done until it runs in the customer's cloud, with automation, monitoring and a clear cost.
This week you deploy the Support Copilot to AWS with Terraform and GitHub Actions: a container on Lambda behind
API Gateway, data in S3 and DynamoDB, secrets in SSM, a hosted model, alarms and a budget. Then you tear it down
cleanly. See `capstones/capstone-4/README.md`.

## Learning objectives

At the end of this week, you can:

- Package a FastAPI app as a Lambda container image and push it to Amazon ECR.
- Load a small precomputed vector index from S3 at start-up.
- Deploy all resources with Terraform from a GitHub Actions workflow using OIDC.
- Monitor the deployment with logs, an error alarm and a budget.
- Estimate the monthly cost and destroy everything with one command.

## Study content

### Choosing a hosting option

For a low-traffic pilot, **Lambda + API Gateway** costs almost nothing when idle. Limits: 15-minute timeout, cold starts, and
response streaming needs extra setup. **ECS Fargate** runs containers all the time (better for steady traffic and long streams, but it
costs money every hour). **EC2** gives full control and full responsibility. Choose by traffic, latency needs, team skills and cost.

### FastAPI on Lambda

Lambda does not speak HTTP natively. The **Mangum** adapter turns API Gateway events into ASGI requests for FastAPI:
`handler = Mangum(app)`. Package the app as a **container image** (up to 10 GB) built from an AWS Lambda Python base image and push it
to **Amazon ECR**. Keep the image small: install only runtime packages.

### Models and vectors in the cloud

Ollama does not run inside Lambda. In the cloud use a hosted model: **Amazon Bedrock** (paid, stays in your AWS account) or the
**Gemini API** (free tier, but data rules differ). The Brightline index is tiny (about 20 chunks), so **precompute embeddings**, save them
as JSON in S3, load them into memory at cold start, and do cosine search with numpy. Use a vector database only when the corpus is large.

### Deployment pipeline

`main` branch → CI (lint, tests, retrieval gate) → build image → push to ECR (tag = commit SHA) → `terraform apply` with the new image tag
→ smoke test (`/health`, one chat) → done. If the smoke test fails, deploy the previous tag (**rollback**). All AWS access in CI goes through OIDC.

### Cost and teardown

Write a **cost model**: requests per month × (Lambda ms + API Gateway + model tokens) + storage + logs. Most of the cost is model tokens.
Add an **AWS Budget** for the project and **tags** (`project=brightline-copilot`) on every resource. `terraform destroy` must remove everything;
check ECR images, log groups and S3 versions, which are easy to forget.

## Diagrams

### Capstone 4 AWS architecture

```mermaid
flowchart LR
  U["Support UI / curl"] -->|HTTPS + JWT| AG["API Gateway HTTP API"]
  AG --> L["Lambda (container): FastAPI + Mangum"]
  L --> S3[("S3: kb + index.json")]
  L --> DDB[("DynamoDB: conversations + feedback")]
  L --> SSM["SSM Parameter Store: secrets"]
  L --> BR["Bedrock (or Gemini API)"]
  L --> CW["CloudWatch logs + alarm"]
  GH["GitHub Actions (OIDC)"] -->|push image| ECR[("ECR")]
  GH -->|terraform apply| AG
  ECR --> L
```

### Deploy and rollback

```mermaid
flowchart TD
  A["merge to main"] --> B["CI green"] --> C["build + push image :sha"] --> D["terraform apply image=:sha"]
  D --> E{"smoke test ok?"}
  E -- yes --> F["done, record version"]
  E -- no --> G["terraform apply image=:previous_sha"] --> H["open incident + postmortem"]
```

## Resources (free, official docs first)

- [AWS Lambda: Deploy Python functions with container images](https://docs.aws.amazon.com/lambda/latest/dg/python-image.html)
- [Mangum (ASGI adapter for Lambda)](https://mangum.fastapiexpert.com/)
- [Amazon ECR: Getting started](https://docs.aws.amazon.com/AmazonECR/latest/userguide/getting-started-cli.html)
- [Terraform: aws_lambda_function (image)](https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/lambda_function)
- [AWS Pricing Calculator](https://calculator.aws/)
- [Capstone 4 brief](../../capstones/capstone-4/README.md)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Lambda container image with Mangum | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Precomputed index in S3 | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Terraform the whole stack | [labs/day-3.md](labs/day-3.md) |
| Thursday | Deploy from GitHub Actions | [labs/day-4.md](labs/day-4.md) |
| Friday | Cost report and teardown | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 23` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Certification:** AWS Certified Developer – Associate (DVA-C03) is on Sunday of week 24. Do 1 hour of DVA-C03 study per day this week (Lambda, API Gateway, DynamoDB, IAM, CI/CD, CloudWatch — you are using all of them).
- Budget check: compare your real AWS spend with your plan in `certifications.md`.
