# Week 23 · Day 4 (Thursday) — Cost model, ADR and executive summary

**Goal:** Give decision makers the numbers and the reasoning.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. From traces and AWS billing, compute cost per chat: model tokens, Runtime vCPU/GB time, Gateway calls, Memory events, KB queries, guardrail units, logs.

2. Make a table for 100, 1,000 and 10,000 chats/day. Name the biggest cost driver and 2 ways to cut it.

3. Write `docs/adr-001-agent-platform.md`: AgentCore vs Lambda (Capstone 4) vs ECS for this customer.

4. Write `docs/executive-summary.md` (one page).

## Check that it works

```bash
ls docs/ && wc -w docs/executive-summary.md
```

**Expected result:** ADR, cost model and a one-page summary (about 300–450 words).

**Done when:** A non-technical manager can decide go/no-go from the summary.

[← Back to week 23](../README.md)
