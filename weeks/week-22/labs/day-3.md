# Week 22 · Day 3 (Wednesday) — AgentCore Gateway: Lambda and MCP tools

**Goal:** Give the agent tools through one governed gateway.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. Gateway charges per tool call (tiny at lab volume). The Lambda runs inside the free allowance.

## Steps

1. Create a Lambda `get_order_tool` that calls your Integration Service (or returns data from a small DynamoDB table if your service is not public).

2. Create a Gateway. Add the Lambda as a target with a tool schema. Configure inbound auth for the gateway (follow the Gateway guide; it uses an identity provider or IAM).

3. (Optional) Add your `brightline-orders` MCP server as a target if it is reachable over HTTPS.

4. Point your agent's MCP client (`mcp_hub.py`) at the Gateway URL. List tools and call `get_order`.

## Check that it works

```bash
python hub_agent.py --gateway "Where is order 42?"
```

**Expected result:** Tools listed from the Gateway, and a `get_order` call through the Gateway in the trace.

## Clean-up

- Delete the gateway targets, the gateway and the Lambda at the end of Capstone 5 if you do not keep them.

**Done when:** The agent reaches tools only through the Gateway with authentication.

[← Back to week 22](../README.md)
