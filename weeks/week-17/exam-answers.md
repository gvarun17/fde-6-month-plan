# Week 17 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**Why Lambda + API Gateway for a low-traffic pilot?** → Near-zero cost when idle and no servers to manage

Pay per request fits pilots.

### Q2 — Answer: B

**What does Mangum do?** → Adapts API Gateway/Lambda events to an ASGI app like FastAPI

It is the bridge between Lambda and ASGI.

### Q3 — Answer: C

**Why precompute embeddings for a small corpus?** → Fast cold start, no extra service, very low cost

Small index fits in memory.

### Q4 — Answer: D

**The cloud index uses Titan embeddings. Query embeddings must use:** → The same embedding model

Different models give incomparable vectors.

### Q5 — Answer: B

**What is the safest way for CI to deploy to AWS?** → OIDC role scoped to repo/branch

Short-lived scoped credentials.

### Q6 — Answer: B

**A smoke test after deploy fails. What next?** → Roll back to the previous image tag, then investigate

Restore service first.

### Q7 — Answer: D

**Which resources are often forgotten in teardown?** → ECR images, S3 object versions, log groups

Check them by hand or with tags.

### Q8 — Answer: B

**Why tag every resource with project=...?** → Cost allocation and finding leftovers

Tags power cost reports and cleanup.

### Q9 — Answer: B

**Most of the copilot's running cost usually comes from:** → Model tokens

Tokens dominate LLM app costs.

### Q10 — Answer: A

**Where should Terraform state live in a team?** → A remote backend (e.g. S3) with locking

Shared, locked state avoids conflicts and leaks.

## Practical — how to grade it

Pass when the README alone is enough, smoke and retrieval gates pass in AWS, and the tagging API shows no resources after destroy.
