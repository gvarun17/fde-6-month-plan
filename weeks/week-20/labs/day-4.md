# Week 20 · Day 4 (Thursday) — One agent, several servers

**Goal:** Connect your LangGraph agent to 3 MCP servers.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Write `mcp_hub.py`: open `Client` sessions to `brightline-orders` (HTTP + token), `tickets` (HTTP + write token) and `github-readonly` (stdio).

2. For each tool, build the model's tool schema from `tool.inputSchema` and name it `server.tool`. Keep a map from name to session.

3. In your LangGraph tool node, route each call to the right session with `call_tool`. Keep the approval interrupt for any tool from the `tickets` server.

4. Ask: "Is there an open issue about the Same Day policy, and where is order 42?"

## Check that it works

```bash
python hub_agent.py "Is there an open issue about the Same Day policy, and where is order 42?"
```

**Expected result:** Tool calls to `github-readonly.list_issues` and `brightline-orders.get_order`, and an answer that names the issue and says order 42 was Delivered.

**Done when:** One agent uses tools from 3 servers, and write tools still need approval.

[← Back to week 20](../README.md)
