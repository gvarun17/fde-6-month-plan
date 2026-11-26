# Week 20 · Day 1 (Monday) — Your first Lambda function

**Goal:** Deploy a Python function with the CLI and read its logs.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. Lambda's always-free allowance covers this lab.

## Steps

1. Create `lambda_hello/app.py`:
   ```python
   import json

   def handler(event, context):
       name = (event or {}).get("name", "FDE")
       print(json.dumps({"msg": "hello", "name": name}))
       return {"statusCode": 200, "body": json.dumps({"hello": name})}
   ```

2. Create an execution role `fde-lambda-basic` with the managed policy `AWSLambdaBasicExecutionRole` (console is fine).

3. Deploy:
   ```bash
   cd lambda_hello && zip fn.zip app.py
   aws lambda create-function --function-name fde-hello --runtime python3.12 \
     --handler app.handler --zip-file fileb://fn.zip \
     --role arn:aws:iam::<ACCOUNT_ID>:role/fde-lambda-basic
   ```

4. Invoke: `aws lambda invoke --function-name fde-hello --payload '{"name":"Ana"}' --cli-binary-format raw-in-base64-out out.json && cat out.json`.

5. Read logs: `aws logs tail /aws/lambda/fde-hello --since 10m`.

## Check that it works

```bash
aws lambda invoke --function-name fde-hello --payload '{"name":"Ana"}' --cli-binary-format raw-in-base64-out /dev/stdout
```

**Expected result:** `{"statusCode": 200, "body": "{\"hello\": \"Ana\"}"}` followed by invocation metadata.

## Clean-up

- `aws lambda delete-function --function-name fde-hello` at the end of the week (or keep it for lab 3).

**Done when:** The function runs and its log line is in CloudWatch.

[← Back to week 20](../README.md)
