# Week 18 · Day 5 (Friday) — Compare the single agent and the multi-agent graph

**Goal:** Decide with evidence which design to ship.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Run your week 10 agent eval cases (`agent_cases.jsonl`) and the week 11 attack cases on: (a) the week 10 loop agent, (b) the LangGraph single agent from lab 2, (c) the supervisor from lab 4.

2. Record: pass rate, average steps, p95 latency and tokens per case.

3. Write `docs/agent-architecture-decision.md` as an ADR (architecture decision record): context, options, decision, consequences.

4. Commit the winning design to your `brightline-copilot` repo on a branch `langgraph`.

## Check that it works

```bash
python eval_agents.py && cat docs/agent-architecture-decision.md | head -30
```

**Expected result:** A table with 3 designs × 4 metrics, and an ADR that picks one with a reason.

**Done when:** Your decision uses numbers, and the attack cases still pass 5/5 on the chosen design.

[← Back to week 18](../README.md)
