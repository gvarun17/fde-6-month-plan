# Week 15 · Day 1 (Monday) — Terraform basics: an S3 bucket

**Goal:** Install Terraform and manage one resource through its full life cycle.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps.

## Steps

1. Install Terraform (see resources). Check `terraform -version`.

2. Create `infra/main.tf`:
   ```hcl
   terraform {
     required_providers { aws = { source = "hashicorp/aws", version = "~> 6.0" } }
   }
   provider "aws" { region = var.region }
   variable "region" { default = "us-east-1" }

   resource "random_id" "s" { byte_length = 4 }
   resource "aws_s3_bucket" "kb" { bucket = "brightline-tf-${random_id.s.hex}" }
   resource "aws_s3_bucket_versioning" "kb" {
     bucket = aws_s3_bucket.kb.id
     versioning_configuration { status = "Enabled" }
   }
   output "bucket" { value = aws_s3_bucket.kb.bucket }
   ```
   (If `~> 6.0` is not available yet, use the version shown in the provider docs.)

3. `terraform init`, `terraform fmt`, `terraform validate`, `terraform plan`, `terraform apply`.

4. Change something (add a tag). Run `plan` and read the diff. Apply.

5. Add `.terraform/`, `*.tfstate*` to `.gitignore`.

## Check that it works

```bash
terraform output -raw bucket && aws s3api get-bucket-versioning --bucket $(terraform output -raw bucket)
```

**Expected result:** The bucket name, then `"Status": "Enabled"`.

## Clean-up

- `terraform destroy` at the end of the lab (or keep for lab 2 and destroy then).

**Done when:** You created, changed and destroyed a resource only with Terraform.

[← Back to week 15](../README.md)
