# Week 21 exam — Infrastructure as code and CI/CD

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 21`

## Multiple-choice questions

### Q1. What does `terraform plan` do?

- A) Shows the changes Terraform would make
- B) Creates resources
- C) Installs providers
- D) Deletes state

### Q2. Why should you not commit Terraform state files?

- A) They can contain secrets and must be shared safely (remote backend)
- B) They are big
- C) They are temporary
- D) Git cannot store them

### Q3. What is CI?

- A) Customer integration
- B) Automatic checks (lint, tests, build) on every change
- C) Cloud infrastructure
- D) Manual testing

### Q4. Why use OIDC instead of AWS access keys in GitHub Actions?

- A) It is required by Terraform
- B) It is faster
- C) Keys are not supported
- D) Short-lived credentials, scoped to repo and branch; no stored secret

### Q5. In an OIDC trust policy, the `sub` condition limits:

- A) The region
- B) The bucket name
- C) The instance type
- D) Which repo/branch can assume the role

### Q6. Where should an app's API key live in AWS?

- A) SSM Parameter Store SecureString or Secrets Manager
- B) In the Docker image
- C) In a public S3 object
- D) In the README

### Q7. What does `needs: test` in a workflow job mean?

- A) Run only after the test job succeeds
- B) Install pytest
- C) Skip tests
- D) Run in parallel

### Q8. Why tag images with the commit SHA?

- A) To save space
- B) Every image traces back to exact code
- C) It looks nice
- D) Registries require it

### Q9. What should run in CI for an LLM app when no model is available in CI?

- A) Nothing
- B) Unit tests and deterministic checks such as retrieval metrics
- C) Only the UI
- D) Full LLM evals always

### Q10. `terraform destroy` is used to:

- A) Format code
- B) Remove the resources managed by the configuration
- C) Upgrade providers
- D) Fix state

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
