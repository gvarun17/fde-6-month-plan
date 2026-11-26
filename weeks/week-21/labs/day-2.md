# Week 21 · Day 2 (Tuesday) — Terraform: Lambda with a role

**Goal:** Deploy a Lambda and its least-privilege role as code.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps.

## Steps

1. Use the `archive_file` data source to zip your `lambda_hello/app.py`.

2. Write `aws_iam_role` (trust: lambda.amazonaws.com), `aws_iam_role_policy_attachment` (AWSLambdaBasicExecutionRole), `aws_lambda_function` and `aws_lambda_function_url` (auth NONE for this test only).

3. Output the function URL. `terraform apply`. Call it with curl.

4. Change the code, apply again, and see that only the function updates.

5. `terraform destroy`. Check in the console that nothing is left.

## Check that it works

```bash
curl -s "$(terraform output -raw url)?name=tf"
```

**Expected result:** A JSON body from your function (for example `{"hello": "FDE"}`; the URL event puts query parameters in `queryStringParameters`).

## Clean-up

- `terraform destroy` — confirm `Destroy complete! Resources: N destroyed.`

**Done when:** Lambda, role and URL are created and destroyed by Terraform.

[← Back to week 21](../README.md)
