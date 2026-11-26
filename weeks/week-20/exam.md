# Week 20 exam — MCP in depth: remote servers, enterprise integrations and agent security

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 20`

## Multiple-choice questions

### Q1. Which MCP primitive is read-only data addressed by a URI?

- A) Prompt
- B) Transport
- C) Resource
- D) Tool

### Q2. When do you use the Streamable HTTP transport?

- A) Only for prompts
- B) For a server that many clients reach over the network
- C) Never
- D) For a local single-user process only

### Q3. In MCP Python SDK v2, the main server class is:

- A) MCPServer
- B) McpApp
- C) FlaskMCP
- D) FastMCP

### Q4. A remote MCP server must have:

- A) Authentication, TLS, logging and rate limits
- B) A GPU
- C) Only a README
- D) No auth for speed

### Q5. What is tool poisoning?

- A) Malicious instructions hidden in a tool's description or results
- B) A broken JSON schema
- C) A slow tool
- D) Too many tools

### Q6. What is a confused deputy?

- A) A component with high privileges that performs actions for a less-privileged caller
- B) A failed deploy
- C) A model that hallucinates
- D) A cache miss

### Q7. Why prefix tool names like `orders.get_order` in a hub?

- A) To save tokens
- B) It looks nice
- C) MCP requires it
- D) To avoid name clashes and route calls to the right server

### Q8. What should a SaaS-wrapping MCP tool return?

- A) The full raw API response
- B) HTML
- C) The API token
- D) Only the fields the agent needs, trimmed

### Q9. Which token should a read-only GitHub MCP server use?

- A) A fine-grained read-only token for one repo
- B) An admin token
- C) No token, scrape the website
- D) Your password

### Q10. Loading every available MCP server for every task leads to:

- A) Better accuracy always
- B) No effect
- C) Faster responses
- D) Worse tool choice, more tokens and more attack surface

## Hands-on practical

### Production-ready MCP server for the Integration Service

Package `brightline-orders-mcp` as a container: Streamable HTTP, bearer auth with read/write scopes, trimmed responses, structured logs, a `/healthz` route, and 6 tests (auth, scopes, each tool, error handling). Add it to your Compose stack next to the Integration Service.

**Steps:**

1. Use MCPServer and mount it in a Starlette/FastAPI app.
2. Read tokens and the API URL from the environment.
3. Write a README section: tools, scopes, example client code, security notes.
4. Run the attack suite against it.

**Check:**

```bash
docker compose up -d orders-mcp && pytest -q tests/test_orders_mcp.py
```

**Pass when:** The container runs, 6 tests pass, and the MCP attack cases pass.
