# Week 15 exam — Infrastructure as code and CI/CD

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 15`

## Multiple-choice questions

### Q1. What does `terraform plan` do?

- A) Deletes state
- B) Creates resources
- C) Installs providers
- D) Shows the changes Terraform would make

### Q2. Why should you not commit Terraform state files?

- A) They are big
- B) They are temporary
- C) Git cannot store them
- D) They can contain secrets and must be shared safely (remote backend)

### Q3. What is CI?

- A) Automatic checks (lint, tests, build) on every change
- B) Cloud infrastructure
- C) Manual testing
- D) Customer integration

### Q4. Why use OIDC instead of AWS access keys in GitHub Actions?

- A) Short-lived credentials, scoped to repo and branch; no stored secret
- B) It is faster
- C) Keys are not supported
- D) It is required by Terraform

### Q5. In an OIDC trust policy, the `sub` condition limits:

- A) Which repo/branch can assume the role
- B) The bucket name
- C) The instance type
- D) The region

### Q6. Where should an app's API key live in AWS?

- A) In a public S3 object
- B) In the Docker image
- C) In the README
- D) SSM Parameter Store SecureString or Secrets Manager

### Q7. What does `needs: test` in a workflow job mean?

- A) Install pytest
- B) Run only after the test job succeeds
- C) Skip tests
- D) Run in parallel

### Q8. Why tag images with the commit SHA?

- A) Every image traces back to exact code
- B) It looks nice
- C) To save space
- D) Registries require it

### Q9. What should run in CI for an LLM app when no model is available in CI?

- A) Unit tests and deterministic checks such as retrieval metrics
- B) Nothing
- C) Full LLM evals always
- D) Only the UI

### Q10. `terraform destroy` is used to:

- A) Fix state
- B) Format code
- C) Remove the resources managed by the configuration
- D) Upgrade providers

## Hands-on practical

### Pull-request quality bar

Open a pull request that breaks the retrieval gate on purpose (for example k=1 and a bad chunk size). Show that CI blocks the merge. Then fix it in the same PR and merge.

**Steps:**

1. Make the breaking change on a branch.
2. Push and open the PR.
3. Screenshot the failed check.
4. Fix, push, wait for green, merge.

**Check:**

```bash
gh pr view --json statusCheckRollup --jq '.statusCheckRollup[].conclusion'
```

**Pass when:** The PR history shows a failed `ci` run, then a successful run, then the merge.
