# Week 17 · Day 5 (Friday) — Streaming chat API with rate limit

**Goal:** Serve the copilot through FastAPI with streaming.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Create `api.py` with `POST /chat` (body: `{"question": str}`), API-key auth from week 9, and `GET /health`.

2. Stream tokens: use the OpenAI client with `stream=True` and return `StreamingResponse(gen(), media_type="text/event-stream")` where `gen()` yields `f"data: {token}\n\n"`.

3. Add a simple in-memory rate limiter: 10 requests per minute per API key; return 429 with `Retry-After`.

4. Test with `curl -N`.

## Check that it works

```bash
curl -N -s -X POST localhost:8000/chat -H 'X-API-Key: s3cret' -H 'Content-Type: application/json' -d '{"question":"How long is the phone warranty?"}' | head -5
```

**Expected result:** Several `data: ...` lines arrive one after another, and the answer says 2 years. The 11th request in a minute returns 429.

**Done when:** Streaming works and the rate limit returns 429.

[← Back to week 17](../README.md)
