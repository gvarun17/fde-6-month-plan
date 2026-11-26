# Capstone 4 — Support Copilot on AWS (end of Phase 4, week 23)

## Problem statement

Brightline's IT team will run the copilot only if it lives in their AWS account, deploys automatically, is monitored, has a known cost,
and can be removed cleanly. Deploy the Capstone 3 copilot to AWS with Terraform and GitHub Actions (OIDC), using managed services,
a hosted model, alarms and a budget, and prove that you can redeploy it from zero.

## Architecture

```mermaid
flowchart LR
  subgraph AWS["AWS account (tag project=brightline-copilot)"]
    AG["API Gateway HTTP API<br/>throttling"] --> L["Lambda (container image)<br/>FastAPI + Mangum"]
    L --> S3[("S3: kb/ + index/index.json<br/>private · versioned")]
    L --> DDB[("DynamoDB: conversations, feedback")]
    L --> SSM["SSM Parameter Store<br/>API keys, JWT public key"]
    L --> BR["Amazon Bedrock<br/>(or Gemini API)"]
    L --> CW["CloudWatch logs (14 d)<br/>metric filter → alarm → SNS email"]
    ECR[("ECR: images :sha, keep last 3")] --> L
    BUD["AWS Budget $5"]
  end
  GH["GitHub Actions"] -->|"OIDC: assume gha-deploy"| AWS
  GH -->|"push :sha"| ECR
  GH -->|"terraform apply image_tag=:sha"| AG
  U["Streamlit UI / curl + JWT"] -->|HTTPS| AG
```

## Technologies

AWS (IAM, Lambda container images, API Gateway, S3, DynamoDB, SSM, Bedrock, CloudWatch, SNS, ECR, Budgets), Terraform (S3 backend), GitHub Actions with OIDC, Docker, Mangum, numpy, PyJWT.

## Requirements (must have)

1. All AWS resources are created by Terraform in `infra/`, with `default_tags` and an S3 state backend.
2. No long-lived AWS keys anywhere. CI uses OIDC; the Lambda role allows only: read `kb/` and `index/` in one bucket, read one SSM path, write two DynamoDB tables, invoke one Bedrock model, write its logs.
3. The API requires a verified JWT (RS256; iss, aud, exp checked) and is throttled.
4. The vector index is built offline with the same embedding model used in the cloud and passes the retrieval gate (hit rate@3 ≥ 0.9).
5. Merge to `main` → CI → image → deploy → smoke test. A manual rollback workflow exists.
6. An error alarm sends an email. A $5 budget exists.
7. `docs/cost.md` gives the cost per 1,000 chats and per month at 3 traffic levels, with the arithmetic.
8. `terraform destroy` + manual checks leave **zero** tagged resources; redeploy from a fresh clone takes < 30 minutes.

## Cost warnings 💲

- Lambda, API Gateway, DynamoDB, S3, SSM (standard) and CloudWatch stay inside free allowances/credits at test traffic.
- **Bedrock tokens cost money** (cents for this project). The Gemini free tier is an alternative, but check its data-use terms.
- ECR storage and CloudWatch logs grow slowly; use the lifecycle policy and 14-day retention.
- **Clean-up is part of the capstone.** Run `terraform destroy`, then check ECR images, S3 object versions, log groups and the state bucket.

## Stretch goals

- Response streaming with a Lambda function URL in streaming mode, or ECS Fargate (compare cost).
- Bedrock Guardrails for PII as a second layer.
- A dev and a prod workspace with different variables.
- An X-Ray or OpenTelemetry trace view.

## Acceptance checklist

- [ ] `curl $API/health` → ok; chat with a valid JWT returns a cited answer; invalid JWT → 401.
- [ ] GitHub Actions run shows: test → image → deploy → smoke test, all green, with an assumed-role ARN in the logs.
- [ ] Alarm fired at least once in testing (screenshot of the email).
- [ ] `docs/cost.md` complete.
- [ ] After destroy: `aws resourcegroupstaggingapi get-resources --tag-filters Key=project,Values=brightline-copilot` → `[]`.
- [ ] Demo video ≤ 7 minutes; tag `v4.0`.

## Show it on GitHub and on your resume

- Put `infra/` in the copilot repo, or in a separate `brightline-copilot-infra` repo. First screen: AWS diagram, the deploy pipeline badge, the cost table.
- Resume bullet: *"Deployed the AI copilot to AWS with Terraform and keyless GitHub Actions (OIDC): Lambda containers, API Gateway with JWT auth, DynamoDB, Bedrock, CloudWatch alarms; documented cost per 1,000 chats and reproducible teardown/redeploy in < 30 min."*

## Interview questions this prepares you for

1. Why Lambda and not ECS or EC2 for this customer? When would you switch?
2. Explain OIDC between GitHub and AWS. What does the trust policy check?
3. What exactly can your Lambda role do, and why nothing more?
4. Your deploy smoke test fails at 5 PM on Friday. What happens next?
5. Where does most of the cost come from, and how would you cut it by 50%?
6. How do you make sure the customer can operate this without you?
