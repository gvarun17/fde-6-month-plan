# Week 17 exam — Capstone 4: deploy the copilot to AWS

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 17`

## Multiple-choice questions

### Q1. Why Lambda + API Gateway for a low-traffic pilot?

- A) Fixed hourly price
- B) No cold starts
- C) Near-zero cost when idle and no servers to manage
- D) Unlimited run time

### Q2. What does Mangum do?

- A) Deploys Terraform
- B) Adapts API Gateway/Lambda events to an ASGI app like FastAPI
- C) Builds Docker images
- D) Embeds text

### Q3. Why precompute embeddings for a small corpus?

- A) It improves the model
- B) Vector DBs are illegal
- C) Fast cold start, no extra service, very low cost
- D) Lambda requires it

### Q4. The cloud index uses Titan embeddings. Query embeddings must use:

- A) No embeddings
- B) Any model
- C) A local model
- D) The same embedding model

### Q5. What is the safest way for CI to deploy to AWS?

- A) Shared admin user
- B) OIDC role scoped to repo/branch
- C) Public bucket
- D) Root keys in secrets

### Q6. A smoke test after deploy fails. What next?

- A) Ignore it
- B) Roll back to the previous image tag, then investigate
- C) Delete the account
- D) Wait a week

### Q7. Which resources are often forgotten in teardown?

- A) Route tables only
- B) None
- C) IAM users only
- D) ECR images, S3 object versions, log groups

### Q8. Why tag every resource with project=...?

- A) Security by default
- B) Cost allocation and finding leftovers
- C) Required by AWS
- D) Faster Lambda

### Q9. Most of the copilot's running cost usually comes from:

- A) IAM
- B) Model tokens
- C) DynamoDB keys
- D) S3 storage

### Q10. Where should Terraform state live in a team?

- A) A remote backend (e.g. S3) with locking
- B) Laptop only
- C) In Git
- D) In a Lambda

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
