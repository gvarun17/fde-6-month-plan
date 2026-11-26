# Week 22 · Day 5 (Friday) — Multi-cloud mapping and cost model

**Goal:** Prepare to deploy the same design on Azure or Google Cloud.

> 💲 **Cost warning:** Free (reading and spreadsheet work). Do not create Azure or Google resources unless you set budgets there first.

## Steps

1. Make a table: for each building block (model API, managed RAG, vector store, agent runtime, tool gateway, memory, safety filters, tracing, secrets, IAM), name the AWS, Azure and Google service and one difference that matters.

2. Estimate monthly cost for 1,000 chats/day on AWS from your own traces (tokens, runtime seconds, gateway calls, memory events, KB queries). Use each provider's pricing page for the same model size on Azure and Google; mark guesses clearly.

3. List 5 questions to ask a customer's cloud team in the first week (accounts, regions, network rules, approved models, data residency).

4. Write it up as `docs/multi-cloud-map.md`.

## Check that it works

```bash
grep -c '|' docs/multi-cloud-map.md
```

**Expected result:** A table with at least 10 rows and a cost estimate section with clearly marked assumptions.

**Done when:** You can explain how to move the copilot to another cloud in 5 minutes.

[← Back to week 22](../README.md)
