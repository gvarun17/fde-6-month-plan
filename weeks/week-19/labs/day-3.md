# Week 19 · Day 3 (Wednesday) — S3: a secure bucket for the knowledge base

**Goal:** Store the Brightline KB in S3 with safe settings.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. Storing a few KB in S3 costs far less than one cent.

## Steps

1. Create a bucket (name must be globally unique):
   ```bash
   BUCKET=brightline-kb-$(date +%s)
   aws s3api create-bucket --bucket $BUCKET --region us-east-1
   aws s3api put-bucket-versioning --bucket $BUCKET --versioning-configuration Status=Enabled
   aws s3api get-public-access-block --bucket $BUCKET
   ```

2. Upload the KB: `aws s3 sync ~/fde/repo/data/kb s3://$BUCKET/kb/`.

3. List: `aws s3 ls s3://$BUCKET/kb/`. Overwrite one file, then list versions: `aws s3api list-object-versions --bucket $BUCKET --prefix kb/warranty.md`.

4. Save the bucket name in your notes. You use it in weeks 20–23.

## Check that it works

```bash
aws s3 ls s3://$BUCKET/kb/ | wc -l
```

**Expected result:** `9` (8 policy files + README.md). Block Public Access shows all four settings `true`.

## Clean-up

- Keep the bucket for later weeks. At the end of week 23: `aws s3 rm s3://$BUCKET --recursive` (also delete old versions in the console) and `aws s3api delete-bucket --bucket $BUCKET`.

**Done when:** The bucket is private, versioned and holds the KB.

[← Back to week 19](../README.md)
