# Week 18 · Day 4 (Thursday) — Design document

**Goal:** Explain the copilot to the customer's technical team.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Write `docs/design.md`: context, goals, non-goals, architecture (diagram), data flow and data handling per provider, security (injection layers, PII, auth), alternatives (fine-tuning vs RAG, one agent vs workflow), risks, rollout, success metrics.

2. Add a cost table: cost per 1,000 chats for Ollama on a server, Gemini, and Bedrock (show your token assumptions).

3. Ask yourself 5 hard questions a CISO would ask and answer them in an FAQ section.

## Check that it works

```bash
grep -c '^## ' docs/design.md
```

**Expected result:** At least `10` sections.

**Done when:** The design doc covers all sections and has a cost table and an FAQ.

[← Back to week 18](../README.md)
