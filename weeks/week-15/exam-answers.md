# Week 15 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: D

**What does `terraform plan` do?** → Shows the changes Terraform would make

Review the plan before apply.

### Q2 — Answer: D

**Why should you not commit Terraform state files?** → They can contain secrets and must be shared safely (remote backend)

Use a remote backend with locking for teams.

### Q3 — Answer: A

**What is CI?** → Automatic checks (lint, tests, build) on every change

Continuous integration catches problems early.

### Q4 — Answer: A

**Why use OIDC instead of AWS access keys in GitHub Actions?** → Short-lived credentials, scoped to repo and branch; no stored secret

Nothing long-lived to leak.

### Q5 — Answer: A

**In an OIDC trust policy, the `sub` condition limits:** → Which repo/branch can assume the role

It scopes the role to specific workflows.

### Q6 — Answer: D

**Where should an app's API key live in AWS?** → SSM Parameter Store SecureString or Secrets Manager

Read it at runtime through the IAM role.

### Q7 — Answer: B

**What does `needs: test` in a workflow job mean?** → Run only after the test job succeeds

Jobs can depend on other jobs.

### Q8 — Answer: A

**Why tag images with the commit SHA?** → Every image traces back to exact code

Traceability for deploys and rollbacks.

### Q9 — Answer: A

**What should run in CI for an LLM app when no model is available in CI?** → Unit tests and deterministic checks such as retrieval metrics

Run LLM evals in a separate job with a model and budget.

### Q10 — Answer: C

**`terraform destroy` is used to:** → Remove the resources managed by the configuration

It is your clean-up tool.

## Practical — how to grade it

Pass when branch protection blocked the merge while CI was red, and the final merge happened only after green.
