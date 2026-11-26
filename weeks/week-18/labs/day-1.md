# Week 18 · Day 1 (Monday) — Assemble the copilot service

**Goal:** Combine agent, RAG, tools and guards behind one API.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Create repo `brightline-copilot` with `copilot/` (agent, retrieval, tools, guards, trace, settings), `api/`, `ui/`, `evals/`, `docs/`.

2. Move your code from weeks 13–17 into modules. One `Settings` object holds provider, model, k, thresholds and the Orders API URL/key.

3. Make the tools call the Capstone 2 Orders API (HTTP) instead of SQLite directly.

4. Start Capstone 2 (`make up`) and the copilot API. Test with curl.

## Check that it works

```bash
curl -s -X POST localhost:8100/chat -H 'X-API-Key: s3cret' -H 'Content-Type: application/json' -d '{"question":"Where is order 42?"}'
```

**Expected result:** An answer that says order 42 was Delivered, and a trace line in traces.jsonl with an API tool span.

**Done when:** The copilot runs as a service on top of Capstone 2.

[← Back to week 18](../README.md)
