# Week 10 · Day 1 (Monday) — Your first tool call

**Goal:** Let the model call one function and use its result.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money. Tool calling works best with `qwen2.5:7b` or `llama3.1:8b` (`ollama pull qwen2.5:7b`, about 4.7 GB).

## Steps

1. Create `tools.py` with `get_order(order_id: int) -> dict` that reads `shop.db` in **read-only** mode: `sqlite3.connect(f"file:{DB}?mode=ro", uri=True)`.

2. Describe the tool:
   ```python
   TOOLS = [{"type": "function", "function": {
     "name": "get_order",
     "description": "Get status, dates, ship mode and total of one Brightline order by its numeric ID.",
     "parameters": {"type": "object", "properties": {"order_id": {"type": "integer"}}, "required": ["order_id"]}}}]
   ```

3. Call `chat(messages, tools=TOOLS)`. Print `tool_calls`. Run the function with the arguments.

4. Send the result back as a message `{"role": "tool", "tool_call_id": ..., "content": json.dumps(result)}` (add the assistant message with the tool call first). Get the final answer. Use the raw OpenAI client here, because `llm.chat()` returns a simplified dict.

## Check that it works

```bash
python first_tool.py "What is the status of order 42?"
```

**Expected result:** A tool call `get_order({'order_id': 42})`, then an answer that says order 42 was Delivered (shipped 2025-12-04, Standard).

**Done when:** The model called the tool and answered from the tool result.

[← Back to week 10](../README.md)
