# Week 23 · Day 5 (Friday) — Demo, publish and tear down

**Goal:** Finish Capstone 5 to portfolio quality and leave no cost behind.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Record a 8-minute demo: problem → multi-agent run with approval → permission test → attack blocked → eval report → cost table → architecture.

2. Update the README: pitch, architecture diagram, demo link, eval table, cost table, ADR link.

3. Tag `v5.0`. Add Capstone 5 to your portfolio and resume.

4. `make destroy`. Then check ECR, log groups, S3 Vectors, Knowledge Bases, guardrails, gateways, memories and runtimes in the console.

## Check that it works

```bash
aws resourcegroupstaggingapi get-resources --tag-filters Key=project,Values=brightline-ops-copilot --query 'ResourceTagMappingList[].ResourceARN'
```

**Expected result:** `[]` after teardown (some services may need a manual check in the console; record what you checked).

## Clean-up

- This lab is the clean-up. Also check Billing → Bills after 24–48 hours for any remaining charges.

**Done when:** Capstone 5 is public with a demo, and no tagged resources remain.

[← Back to week 23](../README.md)
