# Week 20 · Day 2 (Tuesday) — DynamoDB for copilot feedback

**Goal:** Create a table and write/read items from Lambda.

> 💲 **Cost warning:** Uses your AWS account. A new account on the Free plan gets up to $200 in credits for up to 6 months; the steps here stay inside free allowances or cost a few cents. Always do the clean-up steps. DynamoDB on-demand with a few requests costs fractions of a cent.

## Steps

1. Create the table:
   ```bash
   aws dynamodb create-table --table-name copilot_feedback \
     --attribute-definitions AttributeName=pk,AttributeType=S AttributeName=sk,AttributeType=S \
     --key-schema AttributeName=pk,KeyType=HASH AttributeName=sk,KeyType=RANGE \
     --billing-mode PAY_PER_REQUEST
   ```

2. Write a Lambda `feedback_handler` that reads JSON `{conversation_id, rating, comment}` from `event["body"]`, validates it, and calls `boto3.resource("dynamodb").Table("copilot_feedback").put_item(Item={"pk": cid, "sk": iso_timestamp, ...})`.

3. Give its role a policy that allows only `dynamodb:PutItem` and `dynamodb:Query` on this table's ARN.

4. Invoke it 3 times. Query: `aws dynamodb query --table-name copilot_feedback --key-condition-expression 'pk = :c' --expression-attribute-values '{":c":{"S":"conv-1"}}'`.

## Check that it works

```bash
aws dynamodb query --table-name copilot_feedback --key-condition-expression 'pk = :c' --expression-attribute-values '{":c":{"S":"conv-1"}}' --query Count
```

**Expected result:** `3` (the three items you wrote for conv-1).

## Clean-up

- Keep the table for Capstone 4, or delete it: `aws dynamodb delete-table --table-name copilot_feedback`.

**Done when:** Lambda writes items with a least-privilege role and you can query them by key.

[← Back to week 20](../README.md)
