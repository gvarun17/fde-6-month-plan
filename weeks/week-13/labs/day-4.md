# Week 13 · Day 4 (Thursday) — Least-privilege IAM policy

**Goal:** Write and test a policy that allows reading only the KB prefix.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps.

## Steps

1. Write `kb-read-policy.json`:
   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {"Effect": "Allow", "Action": "s3:ListBucket", "Resource": "arn:aws:s3:::BUCKET",
        "Condition": {"StringLike": {"s3:prefix": ["kb/*"]}}},
       {"Effect": "Allow", "Action": "s3:GetObject", "Resource": "arn:aws:s3:::BUCKET/kb/*"}
     ]
   }
   ```
   Replace BUCKET.

2. Create a role that Lambda can assume (trust policy for `lambda.amazonaws.com`) named `brightline-kb-reader` and attach this policy as an inline policy (console or `aws iam create-role` + `put-role-policy`).

3. Use the **IAM Policy Simulator** (console) to test: `s3:GetObject` on `kb/warranty.md` → allowed; `s3:PutObject` → denied; `s3:GetObject` on another bucket → denied.

4. Write in your notes why this role must not have `s3:*`.

## Check that it works

```bash
aws iam get-role-policy --role-name brightline-kb-reader --policy-name kb-read --query 'PolicyDocument.Statement[].Action'
```

**Expected result:** `["s3:ListBucket", "s3:GetObject"]` and the simulator results allowed/denied/denied.

**Done when:** The role can read only the KB prefix.

[← Back to week 13](../README.md)
