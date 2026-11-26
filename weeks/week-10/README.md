# Week 10 — Tool use, agents and MCP

**Phase:** Phase 2 — LLM and agent engineering (weeks 7–12)  
**Dates:** Mon 01 Feb 2027 to Sun 07 Feb 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customers want AI that *does* things: look up an order, check a policy, open a ticket. This needs tool use:
the model asks your code to run a function, and your code returns the result. Agents repeat this in a loop.
The Model Context Protocol (MCP) is a standard way to expose tools to AI apps. This week you build a safe
support agent over the Brightline data and expose its tools with MCP.

## Learning objectives

At the end of this week, you can:

- Explain tool (function) calling and the agent loop.
- Define tools with JSON schemas and execute them safely.
- Build an agent with a step limit, logging and read-only data access.
- Add human-in-the-loop approval for actions that change data.
- Build an MCP server that exposes your tools, and test it with the MCP Inspector.

## Study content

### Tool calling

You describe **tools** to the model: name, description and a JSON schema of the arguments. The model answers with a
**tool call** (`get_order(order_id=42)`) instead of text. Your code runs the function and sends the result back as a `tool`
message. The model then answers the user or calls another tool. The model never runs code itself: **your code is in control**.

### The agent loop

An **agent** is a loop: send messages + tools → if the model calls tools, run them, add the results, repeat → stop when the
model gives a final answer or a **step limit** is reached. Add a **max steps** limit (for example 5), timeouts, and logs of
every step. Simple, well-described tools beat many vague tools. Start with a workflow (fixed steps) when the task is predictable.

### Safe tools

Treat every tool argument as **untrusted input**: the model can be wrong or manipulated. Validate arguments with Pydantic.
Give **least privilege**: open the database read-only, allow only SELECT, add LIMIT, and never pass raw secrets.
Tools that **change** things (create ticket, issue refund) need **confirmation** from a human or a strict policy check.

### Human in the loop

For risky actions, the agent prepares the action and **asks for approval**: "I will create a P2 ticket for order 42. Confirm?"
Only after a yes does your code run it. Log who approved. Brightline's policy also says: hand over to a human when the customer
asks for a person, when the topic is legal, or when the assistant is unsure.

### Model Context Protocol (MCP)

**MCP** is an open protocol that connects AI applications (clients) to tools and data (servers). An MCP server exposes **tools**,
**resources** (read-only data) and **prompts**. One server can work with many AI apps (Claude Desktop, IDEs, agents). The Python SDK
has `MCPServer` (called `FastMCP` in SDK version 1): decorate a function with `@mcp.tool()` and it becomes a tool with a schema from the type hints.

## Diagrams

### Agent loop with tools

```mermaid
sequenceDiagram
  participant U as User
  participant A as Agent code
  participant M as LLM
  participant T as Tools (read-only DB, policy search)
  U->>A: "Where is order 42 and can I still return it?"
  A->>M: messages + tool schemas
  M-->>A: tool_call get_order(42)
  A->>T: get_order(42)
  T-->>A: {status: Delivered, ship_date: 2025-12-04, ...}
  A->>M: tool result
  M-->>A: tool_call search_policy("return window")
  A->>T: search_policy(...)
  T-->>A: returns-policy chunks
  A->>M: tool result
  M-->>A: final answer with citations
  A-->>U: answer (steps logged, max 5)
```

### MCP architecture

```mermaid
flowchart LR
  H1["Claude Desktop / IDE / your agent (MCP client)"] <-->|MCP over stdio or HTTP| S["brightline-mcp server"]
  S --> T1["tool: get_order"]
  S --> T2["tool: search_policy"]
  S --> T3["tool: create_ticket (needs approval)"]
  S --> R1["resource: policy files"]
  T1 --> DB[("shop.db read-only")]
```

## Resources (free, official docs first)

- [Ollama: Tool calling](https://docs.ollama.com/capabilities/tool-calling)
- [Anthropic: Tool use overview](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Model Context Protocol: Introduction](https://modelcontextprotocol.io/introduction)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Your first tool call | [labs/day-1.md](labs/day-1.md) |
| Tuesday | A small support agent | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Guarded SQL tool | [labs/day-3.md](labs/day-3.md) |
| Thursday | Human approval for actions | [labs/day-4.md](labs/day-4.md) |
| Friday | Expose your tools with MCP | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 10` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
