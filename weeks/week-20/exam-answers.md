# Week 20 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**Which MCP primitive is read-only data addressed by a URI?** → Resource

Resources provide context; tools perform actions.

### Q2 — Answer: B

**When do you use the Streamable HTTP transport?** → For a server that many clients reach over the network

stdio is local; Streamable HTTP is remote.

### Q3 — Answer: A

**In MCP Python SDK v2, the main server class is:** → MCPServer

FastMCP was renamed to MCPServer in v2.

### Q4 — Answer: A

**A remote MCP server must have:** → Authentication, TLS, logging and rate limits

It is an API exposed on a network.

### Q5 — Answer: A

**What is tool poisoning?** → Malicious instructions hidden in a tool's description or results

The model reads descriptions, so they can carry attacks.

### Q6 — Answer: A

**What is a confused deputy?** → A component with high privileges that performs actions for a less-privileged caller

Fix it with per-user, least-privilege credentials.

### Q7 — Answer: D

**Why prefix tool names like `orders.get_order` in a hub?** → To avoid name clashes and route calls to the right server

Different servers can have tools with the same name.

### Q8 — Answer: D

**What should a SaaS-wrapping MCP tool return?** → Only the fields the agent needs, trimmed

Less data means fewer tokens and less leak risk.

### Q9 — Answer: A

**Which token should a read-only GitHub MCP server use?** → A fine-grained read-only token for one repo

Least privilege.

### Q10 — Answer: D

**Loading every available MCP server for every task leads to:** → Worse tool choice, more tokens and more attack surface

Load only what the task needs.

## Practical — how to grade it

Must-pass: 401 without a token, write tool refused with a read token, no secrets in logs or responses. Full marks with all 6 tests.
