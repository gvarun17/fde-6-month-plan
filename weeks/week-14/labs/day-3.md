# Week 14 · Day 3 (Wednesday) — API Gateway HTTP API

**Goal:** Give the feedback function a public HTTPS endpoint with throttling.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. HTTP API requests in this lab cost far less than one cent.

## Steps

1. Quick create: `aws apigatewayv2 create-api --name fde-feedback --protocol-type HTTP --target arn:aws:lambda:<region>:<acct>:function:feedback_handler`.

2. Allow API Gateway to invoke the function (`aws lambda add-permission` with principal `apigateway.amazonaws.com`).

3. Find the endpoint URL (`ApiEndpoint` in the output) and call: `curl -s -X POST $URL -d '{"conversation_id":"conv-2","rating":1}'`.

4. Set throttling on the default stage (for example 5 requests/second, burst 10) in the console.

5. Send invalid JSON and check that your function returns 400, not 500.

## Check that it works

```bash
curl -s -o /dev/null -w "%{http_code}\n" -X POST $URL -d '{"conversation_id":"conv-2","rating":1}'
```

**Expected result:** `200` (or `201` if you return that), and `400` for invalid input.

## Clean-up

- Delete the API at the end of the week: `aws apigatewayv2 delete-api --api-id <id>`.

**Done when:** The endpoint works over HTTPS, validates input and is throttled.

[← Back to week 14](../README.md)
