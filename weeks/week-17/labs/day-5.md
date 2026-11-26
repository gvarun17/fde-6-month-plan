# Week 17 · Day 5 (Friday) — Cost report and teardown

**Goal:** Prove you can run it cheaply and remove it completely.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. From your traces, compute average tokens per chat. Write `docs/cost.md`: cost per 1,000 chats and per month at 100, 1,000 and 10,000 chats/day (Lambda, API Gateway, DynamoDB, logs, model tokens).

2. Check the real spend: Billing → Cost Explorer, filter by tag `project=brightline-copilot` (activate the cost-allocation tag first).

3. Record a 7-minute demo of the cloud deployment (architecture, a live chat, an alarm, the cost page).

4. Tear down: `terraform destroy`. Then check ECR, S3 (all versions), CloudWatch log groups, DynamoDB and SSM. Delete leftovers.

5. Keep `infra/` in Git so that anyone can recreate the stack in 15 minutes.

## Check that it works

```bash
aws resourcegroupstaggingapi get-resources --tag-filters Key=project,Values=brightline-copilot --query 'ResourceTagMappingList[].ResourceARN'
```

**Expected result:** `[]` after teardown (it can take a few minutes for deleted resources to disappear from this list).

## Clean-up

- This lab *is* the clean-up. Also delete the Terraform state bucket if you will not redeploy.

**Done when:** You have a cost report, a demo video, and zero tagged resources left.

[← Back to week 17](../README.md)
