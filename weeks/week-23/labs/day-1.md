# Week 23 · Day 1 (Monday) — Integrate the multi-agent system

**Goal:** Connect supervisor, specialists, tools, retrieval, guardrails and memory.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on.

## Steps

1. Create branch `capstone-5` in `brightline-copilot`. Add modules: `copilot/graph.py` (supervisor + specialists), `copilot/tools_gateway.py`, `copilot/retrieval.py` (KB or pgvector with role filter), `copilot/guarded_llm.py`, `copilot/memory.py`.

2. Make one settings object choose: retrieval backend, model ID, guardrail ID/version, gateway URL, memory ID.

3. Run the full flow locally against the AWS services (Bedrock, KB, Gateway, Memory) with your own AWS profile.

4. Fix interface problems before you deploy.

## Check that it works

```bash
python -m copilot.cli "Where is order 42 and can I still return it? Open a ticket if needed."
```

**Expected result:** Hops: supervisor → order_agent → policy_agent → ticket_agent (interrupt). The answer covers status and the return rule with citations, and asks for approval.

**Done when:** The full flow works locally against AWS services.

[← Back to week 23](../README.md)
