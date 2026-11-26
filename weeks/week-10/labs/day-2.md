# Week 10 · Day 2 (Tuesday) — A small support agent

**Goal:** Build an agent loop with 3 read-only tools and a step limit.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Add tools: `search_policy(query)` (your RAG retriever, returns top 3 chunks with sources) and `customer_orders(customer_id, limit=5)`.

2. Write `agent.py` with `run(question, max_steps=5)`: loop, execute each tool call, append results, stop on final text or the limit. Log every step to `agent_log.jsonl` (tool, args, ms, ok).

3. Validate tool arguments with Pydantic models before you run them. Return a clear error to the model on bad arguments.

4. Test: "Order 42 arrived damaged on Dec 6. Can I return it and do I pay for the label?"

## Check that it works

```bash
python agent.py "Order 42 arrived damaged. Can I return it and do I pay for the label?" && tail -3 agent_log.jsonl
```

**Expected result:** The agent calls `get_order` and `search_policy`, and answers: damaged items are refunded in full, report within 7 days, and the label is free. Steps ≤ 5.

**Done when:** The agent uses at least 2 tools, cites the policy, and every step is logged.

[← Back to week 10](../README.md)
