# Week 23 exam — Capstone 4: deploy the copilot to AWS

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 23`

## Multiple-choice questions

### Q1. Why Lambda + API Gateway for a low-traffic pilot?

- A) Unlimited run time
- B) Near-zero cost when idle and no servers to manage
- C) Fixed hourly price
- D) No cold starts

### Q2. What does Mangum do?

- A) Adapts API Gateway/Lambda events to an ASGI app like FastAPI
- B) Embeds text
- C) Deploys Terraform
- D) Builds Docker images

### Q3. Why precompute embeddings for a small corpus?

- A) It improves the model
- B) Fast cold start, no extra service, very low cost
- C) Lambda requires it
- D) Vector DBs are illegal

### Q4. The cloud index uses Titan embeddings. Query embeddings must use:

- A) Any model
- B) No embeddings
- C) The same embedding model
- D) A local model

### Q5. What is the safest way for CI to deploy to AWS?

- A) Root keys in secrets
- B) Shared admin user
- C) Public bucket
- D) OIDC role scoped to repo/branch

### Q6. A smoke test after deploy fails. What next?

- A) Roll back to the previous image tag, then investigate
- B) Delete the account
- C) Ignore it
- D) Wait a week

### Q7. Which resources are often forgotten in teardown?

- A) None
- B) ECR images, S3 object versions, log groups
- C) Route tables only
- D) IAM users only

### Q8. Why tag every resource with project=...?

- A) Cost allocation and finding leftovers
- B) Faster Lambda
- C) Required by AWS
- D) Security by default

### Q9. Most of the copilot's running cost usually comes from:

- A) S3 storage
- B) IAM
- C) Model tokens
- D) DynamoDB keys

### Q10. Where should Terraform state live in a team?

- A) Laptop only
- B) A remote backend (e.g. S3) with locking
- C) In a Lambda
- D) In Git

## Hands-on practical

### Redeploy from zero

After teardown, redeploy the full stack from a fresh clone using only the README and the pipeline. Time it. Then destroy it again.

**Steps:**

1. Fresh clone.
2. Follow the README deploy section exactly.
3. Run the smoke test and the retrieval gate.
4. Destroy and confirm zero tagged resources.

**Check:**

```bash
time make deploy && make smoke && make destroy
```

**Pass when:** Redeploy works from the README in under 30 minutes and ends with zero tagged resources.
