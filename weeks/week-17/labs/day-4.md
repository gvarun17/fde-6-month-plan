# Week 17 · Day 4 (Thursday) — Deploy from GitHub Actions

**Goal:** Ship every merge to main automatically with OIDC and a smoke test.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Add a `deploy` job after `image`: assume `gha-deploy` with OIDC, push the image to ECR with tag `${{ github.sha }}`, run `terraform apply -auto-approve -var image_tag=${{ github.sha }}` in `infra/`.

2. Store Terraform state in an S3 backend with locking (create the state bucket once by hand or with a small bootstrap config).

3. Add a smoke-test step: `curl -f $API/health` and one chat request that must contain a citation.

4. Add a manual `workflow_dispatch` job `rollback` that applies a given previous tag.

5. Make a small change, merge, and watch it deploy.

## Check that it works

```bash
gh run list --workflow ci --limit 1
```

**Expected result:** `completed success` with deploy and smoke-test steps green.

**Done when:** A merge to main deploys automatically and a rollback job exists.

[← Back to week 17](../README.md)
