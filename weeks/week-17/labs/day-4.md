# Week 17 · Day 4 (Thursday) — Cache, timeouts and fallback

**Goal:** Make the copilot cheaper and more reliable.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Add an answer cache: key = hash(normalized question + prompt version + model); value = answer; TTL 24 h (`dict` or SQLite).

2. Cache embeddings of chunks so that re-indexing unchanged files does not call the model.

3. Add a timeout to LLM calls (`OpenAI(..., timeout=20)`) and 1 retry.

4. Add a fallback: if the main model fails or times out, try a smaller model; if both fail, return "Sorry, I can't answer right now. A support agent will help you." and set `handover: true`.

5. Stop Ollama (`ollama stop` / quit the app) during a request to test the fallback message.

## Check that it works

```bash
python agent.py "Is support open on Sunday?"; python agent.py "Is support open on Sunday?"; python trace_report.py | tail -2
```

**Expected result:** The second call is a cache hit (a few ms, 0 tokens). With Ollama stopped, the safe fallback message appears instead of a traceback.

**Done when:** Cache hits are visible in traces and failures give a safe message.

[← Back to week 17](../README.md)
