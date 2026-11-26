# Week 21 — Infrastructure as code and CI/CD

**Phase:** Phase 4 — Cloud and production delivery (weeks 19–23)  
**Dates:** Mon 19 Apr 2027 to Sun 25 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

At a customer you cannot click through a console for every environment. You describe infrastructure as
code, review it like code, and deploy it with a pipeline. Customers' platform teams expect Terraform and CI/CD, and
security teams expect no long-lived cloud keys in CI. This week you learn Terraform, GitHub Actions, container
registries, OIDC deployment and secret management.

## Learning objectives

At the end of this week, you can:

- Explain infrastructure as code, state, plan and apply.
- Write Terraform for S3, IAM and Lambda, and destroy it cleanly.
- Build a GitHub Actions workflow that lints, tests and runs the eval gate.
- Build and push a Docker image to GitHub Container Registry.
- Deploy to AWS from GitHub Actions with OIDC (no stored keys) and use SSM Parameter Store for secrets.

## Study content

### Infrastructure as code (IaC)

**IaC** describes cloud resources in files that you keep in Git. Benefits: review, repeatability, and the same setup in dev and prod.
**Terraform** uses HCL files, **providers** (AWS, GitHub...), and a **state** file that records what exists. `terraform plan` shows
the changes; `terraform apply` makes them; `terraform destroy` removes them. Keep state remote (S3) in teams, and never commit it.

### Terraform building blocks

A **resource** creates something (`aws_s3_bucket`). A **data source** reads something that exists. **Variables** make code reusable;
**outputs** print values (a URL). **Modules** group resources. Use `terraform fmt` and `terraform validate`. Pin provider versions.

### CI/CD with GitHub Actions

**CI** (continuous integration) runs checks on every push and pull request: lint, unit tests, build, eval gate. **CD** (continuous
delivery/deployment) ships a tested version. A **workflow** file (`.github/workflows/ci.yml`) has **triggers** (`on: push`), **jobs**
and **steps**. Public repositories get free minutes on GitHub-hosted runners.

### OIDC: deploy without stored keys

Old way: put AWS access keys in CI secrets (risky; they leak and never expire). New way: **OIDC**. GitHub gives each workflow run
a signed token; AWS trusts GitHub's identity provider and lets the workflow assume a role **only** for your repo and branch.
Credentials last minutes. Use the `aws-actions/configure-aws-credentials` action.

### Secrets management

Keep secrets out of code, images and logs. In CI use **GitHub Actions secrets**. In AWS use **SSM Parameter Store** (SecureString;
standard parameters have no extra charge) or **Secrets Manager** (rotation built in; charged per secret per month). Apps read
secrets at start-up through their IAM role.

## Diagrams

### Terraform workflow

```mermaid
flowchart LR
  W["write .tf files"] --> F["terraform fmt / validate"]
  F --> P["terraform plan (review diff)"]
  P --> A["terraform apply"]
  A --> S[("state")]
  A --> C["cloud resources"]
  C --> D["terraform destroy (clean-up)"]
```

### CI/CD pipeline with OIDC

```mermaid
flowchart LR
  PR["push / pull request"] --> L["lint (ruff)"] --> T["unit tests"] --> E["eval gate (smoke)"] --> B["docker build"]
  B --> R["push to GHCR"]
  R --> M{"main branch?"}
  M -- yes --> O["OIDC: assume AWS deploy role"] --> TF["terraform apply"]
  M -- no --> X["stop (PR checks only)"]
```

## Resources (free, official docs first)

- [Terraform: Get started with AWS](https://developer.hashicorp.com/terraform/tutorials/aws-get-started)
- [Terraform AWS provider docs](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [GitHub Actions: Quickstart](https://docs.github.com/en/actions/writing-workflows/quickstart)
- [GitHub Docs: Configuring OpenID Connect in AWS](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)
- [aws-actions/configure-aws-credentials](https://github.com/aws-actions/configure-aws-credentials)
- [GitHub Container Registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)
- [AWS Systems Manager Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Terraform basics: an S3 bucket | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Terraform: Lambda with a role | [labs/day-2.md](labs/day-2.md) |
| Wednesday | CI with GitHub Actions | [labs/day-3.md](labs/day-3.md) |
| Thursday | Build and push an image to GHCR | [labs/day-4.md](labs/day-4.md) |
| Friday | OIDC deploy role and SSM parameters | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 21` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
