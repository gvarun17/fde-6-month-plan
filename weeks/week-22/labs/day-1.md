# Week 22 · Day 1 (Monday) — Structured logs, metric filter and alarm

**Goal:** Get an email when your Lambda logs too many errors.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. A few custom metrics and one alarm fit inside the CloudWatch free allowance.

## Steps

1. Make your feedback Lambda log JSON lines: `{"level": "ERROR", "event": "bad_input", ...}`.

2. Create a metric filter on its log group with pattern `{ $.level = "ERROR" }` → metric `Brightline/ErrorCount`.

3. Create an SNS topic, subscribe your email, confirm it.

4. Create an alarm: `ErrorCount` sum > 5 in 5 minutes → SNS topic.

5. Send 10 invalid requests. Wait for the email. Then fix and see the alarm return to OK.

## Check that it works

```bash
aws cloudwatch describe-alarms --alarm-names brightline-errors --query 'MetricAlarms[].StateValue' --output text
```

**Expected result:** `ALARM` after the bad requests, then `OK` after some minutes without errors. You receive an email.

## Clean-up

- Delete the alarm, metric filter and SNS topic at the end of week 23 if you stop the project.

**Done when:** An alarm fired from your own log data and you received the email.

[← Back to week 22](../README.md)
