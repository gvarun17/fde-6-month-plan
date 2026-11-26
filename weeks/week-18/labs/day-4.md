# Week 18 · Day 4 (Thursday) — Supervisor with specialist agents

**Goal:** Split the copilot into a supervisor and 3 specialists.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Make 3 specialists, each a small tool graph with its own prompt and tools: `policy_agent` (search_policy), `order_agent` (get_order, customer_orders), `ticket_agent` (prepare + interrupt + create_ticket).

2. Make a `supervisor` node: a small LLM call with JSON output `{"next": "policy|order|ticket|finish", "reason": "..."}`, validated with Pydantic. Add a rule-based fallback if the JSON is invalid.

3. Let the supervisor call more than one specialist for mixed questions ("Where is order 42 and what is the return window?"). Limit the supervisor to 4 hops.

4. Log each hop (agent, reason, ms, tokens) to your trace file.

## Check that it works

```bash
python supervisor.py "Where is order 42 and what is the return window for chairs?"
```

**Expected result:** The supervisor calls `order_agent` and then `policy_agent`, and the final answer covers both (Delivered; furniture 14 days) with a citation.

**Done when:** Mixed questions use 2 specialists, and every hop is traced.

[← Back to week 18](../README.md)
