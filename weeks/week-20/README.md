# Week 20 — MCP in depth: remote servers, enterprise integrations and agent security

**Phase:** Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)  
**Dates:** Mon 12 Apr 2027 to Sun 18 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customers want their agents to reach many systems: ticketing, CRM, code hosting, data warehouses. MCP is becoming the
standard way to plug these in, and FDEs often build the MCP servers for a customer's internal APIs. This week you build remote
MCP servers over HTTP, connect one agent to several servers, wrap a real SaaS API, and learn the security risks that come with
tools you did not write.

## Learning objectives

At the end of this week, you can:

- Explain MCP primitives (tools, resources, prompts) and transports (stdio vs Streamable HTTP).
- Build and call a remote MCP server over Streamable HTTP with the MCP Python SDK v2.
- Protect a remote MCP server with bearer tokens and least-privilege scopes.
- Connect one agent to several MCP servers and convert their tools for the model.
- Recognize MCP-specific risks: tool poisoning, over-broad tokens, confused deputy, and data exfiltration.

## Study content

### MCP primitives

**Tools** are functions the model can call (they can change things). **Resources** are read-only data addressed by a URI
(`policy://returns`), which the app can load into context. **Prompts** are reusable prompt templates with arguments. A good server exposes
few, well-described tools, and uses resources for reference data.

### Transports

**stdio:** the client starts the server as a local process and talks through standard input/output. Simple, local, one user.
**Streamable HTTP:** the server runs as a web service at a URL (for example `/mcp`); many clients connect over the network.
Remote servers need authentication, TLS, rate limits and logging, like any API.

### Authentication for remote servers

A remote MCP server must know who calls it. Simple setups use a bearer token checked by middleware or a reverse proxy. The MCP
specification defines OAuth 2.1-based authorization so users can grant an agent limited access. Use **scopes** (read vs write),
short-lived tokens, and per-user identity, so the agent acts with the user's rights, not with an admin key.

### Many servers, one agent

An agent can connect to several MCP servers (for example `brightline-orders`, `github`, `tickets`). The client lists the tools of each
server, prefixes names to avoid clashes (`orders.get_order`), converts each tool's `inputSchema` to the model's tool format, and routes
each call to the right server. Fewer tools per step give better tool choice: load only the servers a task needs.

### MCP security risks

**Tool poisoning:** a malicious tool description or result contains instructions for the model. **Over-broad tokens:** a server holds an admin
token and any user can trigger admin actions (a **confused deputy**). **Exfiltration:** a tool sends data to an outside URL. Defenses: install servers
only from trusted sources, review tool descriptions, pin versions, least-privilege tokens per user, approval for write tools, egress limits, and logs of every call.

## Diagrams

### One agent, several MCP servers

```mermaid
flowchart LR
  A["Agent (LangGraph)"] --> C["MCP client manager"]
  C -->|"Streamable HTTP + bearer"| S1["brightline-orders MCP<br/>tools: get_order, customer_orders"]
  C -->|"Streamable HTTP + bearer"| S2["tickets MCP<br/>tools: create_ticket (approval)"]
  C -->|"stdio"| S3["github MCP (read-only token)<br/>tools: list_issues"]
  S1 --> API["Integration Service API"]
  S2 --> T[("tickets")]
  S3 --> GH["GitHub REST API"]
```

### Confused-deputy risk

```mermaid
flowchart TD
  U["Public user"] --> AG["Agent"]
  AG --> SV["MCP server holding an ADMIN token"]
  SV --> SYS["Customer system: admin rights"]
  X["Fix: pass the user's own scoped token, approval for writes, audit log"] -.-> SV
```

## Resources (free, official docs first)

- [MCP specification: Architecture overview](https://modelcontextprotocol.io/docs/learn/architecture)
- [MCP specification: Transports](https://modelcontextprotocol.io/specification/latest/basic/transports)
- [MCP specification: Authorization](https://modelcontextprotocol.io/specification/latest/basic/authorization)
- [MCP Python SDK (v2 docs and migration guide)](https://py.sdk.modelcontextprotocol.io/)
- [MCP: Security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices)
- [GitHub REST API: Issues](https://docs.github.com/en/rest/issues/issues)
- [Tested reference: remote server + client (SDK v2)](../../solutions/week-20-mcp/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Remote MCP server over Streamable HTTP | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Protect the remote server | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Wrap a SaaS API as an MCP server | [labs/day-3.md](labs/day-3.md) |
| Thursday | One agent, several servers | [labs/day-4.md](labs/day-4.md) |
| Friday | Attack your MCP setup | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 20` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
