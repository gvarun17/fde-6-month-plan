# Week 21 · Day 2 (Tuesday) — Converse with tool use

**Goal:** Run your order tool through Bedrock's native tool calling.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on.

## Steps

1. Define `toolConfig` with a `toolSpec` for `get_order` (name, description, `inputSchema.json`).

2. Call `converse(modelId=..., messages=..., toolConfig=...)`. When `stopReason == "tool_use"`, run the tool and send a `toolResult` content block back.

3. Loop until the model returns final text (max 4 turns).

4. Add a Bedrock provider option to your LangGraph agent's LLM node (or use `langchain-aws` `ChatBedrockConverse`). Run 5 agent eval cases.

## Check that it works

```bash
python bedrock_tools.py "What is the status of order 42?"
```

**Expected result:** A `toolUse` block for `get_order` with `order_id: 42`, then a final answer: Delivered, shipped 2025-12-04.

**Done when:** Bedrock tool use works and passes at least 4 of 5 agent cases.

[← Back to week 21](../README.md)
