# Week 21 · Day 5 (Friday) — OIDC deploy role and SSM parameters

**Goal:** Let GitHub Actions deploy to AWS without stored keys, and store secrets in SSM.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. SSM standard parameters have no extra charge.

## Steps

1. In IAM, add the identity provider `token.actions.githubusercontent.com` (audience `sts.amazonaws.com`).

2. Create role `gha-deploy` with a trust policy that allows only your repo's main branch:
   ```json
   "Condition": {"StringEquals": {"token.actions.githubusercontent.com:aud": "sts.amazonaws.com"},
     "StringLike": {"token.actions.githubusercontent.com:sub": "repo:<you>/brightline-copilot:ref:refs/heads/main"}}
   ```
   Give it only the permissions your Terraform needs (start narrow, add when plan fails).

3. Store secrets: `aws ssm put-parameter --name /brightline/api_key --type SecureString --value "$(openssl rand -hex 16)"`.

4. Add a workflow job that uses `aws-actions/configure-aws-credentials@v4` with `role-to-assume` and runs `aws sts get-caller-identity`.

5. Confirm that a run from another branch cannot assume the role.

## Check that it works

```bash
aws ssm get-parameter --name /brightline/api_key --with-decryption --query Parameter.Type --output text
```

**Expected result:** `SecureString`, and the workflow log shows the `gha-deploy` assumed-role ARN.

## Clean-up

- Keep the role and parameter for Capstone 4. Delete them after week 23 if you stop the project.

**Done when:** CI assumes an AWS role through OIDC and no AWS keys exist in GitHub secrets.

[← Back to week 21](../README.md)
