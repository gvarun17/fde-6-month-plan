# Week 22 — Cloud AI on AWS II: AgentCore, agent memory and multi-cloud AI

**Phase:** Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)  
**Dates:** Mon 26 Apr 2027 to Sun 02 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Running agents in production needs more than a model: isolated sessions, identity, tool gateways, memory and
observability. AWS packages these as Amazon Bedrock AgentCore, and Azure and Google offer similar platforms. Customers will ask
you to deploy into whichever one they use. This week you deploy your LangGraph agent to AgentCore Runtime, expose tools through
AgentCore Gateway, add memory, and map the same design to Azure and Google Cloud.

## Learning objectives

At the end of this week, you can:

- Explain AgentCore's parts: Runtime, Gateway, Memory, Identity and Observability.
- Deploy a LangGraph agent to AgentCore Runtime and invoke it.
- Expose a Lambda function and your MCP server as agent tools through AgentCore Gateway.
- Add short-term and long-term memory to the agent, with privacy rules.
- Map your architecture to Azure AI Foundry and Google Vertex AI, and estimate cost on each.

## Study content

### AgentCore in one page

**Amazon Bedrock AgentCore** is a set of managed services for agents. **Runtime** runs your agent code (any framework, such as LangGraph)
in isolated sessions and bills for the CPU and memory actually used. **Gateway** turns APIs and Lambda functions into MCP-compatible tools
and connects to existing MCP servers. **Memory** stores short-term conversation events and long-term facts. **Identity** handles inbound
auth and outbound credentials for tools. **Observability** sends traces and metrics to CloudWatch. You can use each part alone.

### Runtime model

You wrap your agent in an entry point (the AgentCore Python SDK provides an app object and an `@entrypoint` decorator), package it as a
container, and deploy it. Each user session runs isolated. Pricing is consumption-based (vCPU-hours and GB-hours while a session is active,
with CPU not charged while waiting for I/O on current versions; check the pricing page). Watch for **hidden network costs**: sample stacks
that put the agent in a VPC with a NAT gateway can cost about $30+ per month even when idle.

### Memory for agents

**Short-term memory** keeps the recent turns of one session. **Long-term memory** extracts durable facts or summaries (for example
"customer prefers email updates") and makes them searchable across sessions. Memory is personal data: store only what is needed, separate
it per user (namespaces), set retention, allow deletion, and never let one user's memory reach another user's session.

### Gateway and identity

Gateway gives agents one controlled entry point to tools: it can wrap Lambda functions and APIs (from an OpenAPI spec) as MCP tools, and
search tools by meaning so the agent sees only relevant ones. Identity lets the agent call tools with **the user's** delegated rights (OAuth)
or with a scoped service credential. This addresses the confused-deputy risk from week 20 at platform level.

### Multi-cloud map

**Azure:** Azure AI Foundry (models, agents service, AI Search for RAG, content safety). **Google Cloud:** Vertex AI (Gemini and other models,
Agent Builder / Agent Engine, Vertex AI Search, model armor/safety). Concepts transfer: model access, managed RAG, agent runtime, tool
connectors, safety filters, tracing, IAM. An FDE learns the customer's cloud quickly by mapping these building blocks.

## Diagrams

### AgentCore deployment of the copilot

```mermaid
flowchart LR
  U["Support UI (JWT)"] --> RT["AgentCore Runtime<br/>LangGraph supervisor (container)"]
  RT --> MEM["AgentCore Memory<br/>short-term + long-term (per user namespace)"]
  RT --> GW["AgentCore Gateway (MCP)"]
  GW --> L1["Lambda: get_order → Integration API"]
  GW --> M1["brightline-orders MCP server"]
  RT --> BR["Bedrock model + Guardrail"]
  RT --> KB["Knowledge Base (S3 Vectors)"]
  RT --> OBS["Observability → CloudWatch"]
  ID["AgentCore Identity"] -.-> GW
```

### Same design, three clouds

```mermaid
flowchart TD
  A["Agent runtime"] --- AWS1["AWS: AgentCore Runtime"]
  A --- AZ1["Azure: AI Foundry Agent Service"]
  A --- GC1["Google: Vertex AI Agent Engine"]
  R["Managed RAG"] --- AWS2["Bedrock Knowledge Bases"]
  R --- AZ2["Azure AI Search"]
  R --- GC2["Vertex AI Search"]
  S["Safety filters"] --- AWS3["Bedrock Guardrails"]
  S --- AZ3["Azure AI Content Safety"]
  S --- GC3["Model Armor"]
```

## Resources (free, official docs first)

- [Amazon Bedrock AgentCore: Overview](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Amazon Bedrock AgentCore pricing](https://aws.amazon.com/bedrock/agentcore/pricing/)
- [AgentCore Runtime: Get started](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-getting-started.html)
- [AgentCore Gateway](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html)
- [AgentCore Memory](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html)
- [Azure AI Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)
- [Google Cloud Vertex AI documentation](https://cloud.google.com/vertex-ai/docs)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Wrap the agent for AgentCore Runtime | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Deploy to AgentCore Runtime | [labs/day-2.md](labs/day-2.md) |
| Wednesday | AgentCore Gateway: Lambda and MCP tools | [labs/day-3.md](labs/day-3.md) |
| Thursday | Agent memory with privacy rules | [labs/day-4.md](labs/day-4.md) |
| Friday | Multi-cloud mapping and cost model | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 22` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
