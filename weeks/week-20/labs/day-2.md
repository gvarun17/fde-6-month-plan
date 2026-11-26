# Week 20 · Day 2 (Tuesday) — Protect the remote server

**Goal:** Require a bearer token and separate read and write scopes.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Put the MCP server behind a small check: run it inside a FastAPI/Starlette app (mount `mcp.streamable_http_app()`) with middleware that requires `Authorization: Bearer <token>` and returns 401 otherwise. (Check the SDK docs for the current helper names; the SDK also supports OAuth token verification.)

2. Use two tokens from the environment: `READ_TOKEN` (can list and call read tools) and `WRITE_TOKEN` (can also call `create_ticket`). Reject a write tool call with a read token.

3. Log every call: time, token name (never the token value), tool, arguments (masked) and result size.

4. Test with curl (no token → 401) and with the Python client (pass headers).

## Check that it works

```bash
curl -s -o /dev/null -w "%{http_code}\n" -X POST http://127.0.0.1:8765/mcp -H 'Content-Type: application/json' -d '{}'
```

**Expected result:** `401` without a token. With `READ_TOKEN`, read tools work and `create_ticket` is refused.

**Done when:** The server rejects unauthenticated calls and enforces read/write scopes.

[← Back to week 20](../README.md)
