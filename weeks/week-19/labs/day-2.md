# Week 19 · Day 2 (Tuesday) — AWS CLI with a named profile

**Goal:** Use the CLI with short-lived credentials from Identity Center.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps.

## Steps

1. Install AWS CLI v2 (see resources). Check `aws --version`.

2. Run `aws configure sso --profile fde`. Enter the portal URL and region (for example `us-east-1`). A browser window opens to approve.

3. Test: `aws sts get-caller-identity --profile fde`.

4. Set the default for this shell: `export AWS_PROFILE=fde`. When the session expires, run `aws sso login`.

5. List regions: `aws ec2 describe-regions --query 'Regions[].RegionName' --output text`.

## Check that it works

```bash
aws sts get-caller-identity --profile fde --query Arn --output text
```

**Expected result:** An ARN like `arn:aws:sts::123456789012:assumed-role/AWSReservedSSO_AdministratorAccess_.../you`.

**Done when:** The CLI works with temporary credentials and no access keys are stored on disk.

[← Back to week 19](../README.md)
