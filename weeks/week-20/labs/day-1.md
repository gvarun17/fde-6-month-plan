# Week 20 · Day 1 (Monday) — Remote MCP server over Streamable HTTP

**Goal:** Run an MCP server as a web service and call it from a Python client.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. `pip install "mcp[cli]"` and check `mcp version` (this course uses SDK v2, where the server class is `MCPServer`).

2. Copy `solutions/week-20-mcp/server.py`. It defines a tool `get_order`, a resource `policy://returns` and a prompt `support_reply`.

3. Start it: `python server.py` (it listens on `http://127.0.0.1:8765/mcp`).

4. Run `python client.py`. It lists tools, calls `get_order(42)`, reads the resource and gets the prompt.

5. Replace the fake `ORDERS` dict with a call to your Integration Service API (week 6) using `requests` and the API key from the environment.

## Check that it works

```bash
python client.py
```

**Expected result:** `tools: ['get_order']`, then order 42 with status Delivered, then the policy text and `prompt messages: 1`.

**Done when:** The server answers over HTTP and returns real data from your Integration Service.

[← Back to week 20](../README.md)
