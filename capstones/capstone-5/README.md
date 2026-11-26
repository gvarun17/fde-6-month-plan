# Capstone 5 — Multi-agent Operations Copilot on AWS (end of Phase 4, week 23)

## Problem statement

Brightline's pilot (Capstones 3–4) worked, and now the operations team wants more: one assistant that answers policy questions
for public customers and internal playbooks for support staff, looks up orders, checks related engineering issues, creates tickets
only with approval, remembers each agent's preferences, and runs on a managed agent platform that the cloud team can operate.
Build a multi-agent system on Amazon Bedrock AgentCore with governed tools, permission-aware managed RAG, guardrails and memory,
and prove its quality, safety and cost.

## Architecture

```mermaid
flowchart LR
  UI["Support UI (Streamlit) + JWT (roles: public / support)"] --> RT["AgentCore Runtime<br/>LangGraph supervisor"]
  RT --> PA["policy_agent"]
  RT --> OA["order_agent"]
  RT --> EA["engineering_agent"]
  RT --> TA["ticket_agent<br/>interrupt → approval"]
  PA --> RAG["Retrieval: Bedrock KB on S3 Vectors<br/>(or pgvector + rerank) · role filter"]
  OA --> GW["AgentCore Gateway (MCP)"]
  EA --> GW
  TA --> GW
  GW --> L["Lambda: get_order / create_ticket → Integration Service"]
  GW --> GH["github-readonly MCP (issues)"]
  RT --> MEM["AgentCore Memory<br/>per-user namespaces, masked"]
  RT --> BR["Bedrock model + Guardrail<br/>(PII mask, legal topic, grounding)"]
  RT --> OBS["Observability → CloudWatch, alarms"]
  EV["Cloud eval suite"] --> RT
```

## Technologies

LangGraph (supervisor, checkpoints, interrupts), Amazon Bedrock (Converse with tool use, Knowledge Bases with S3 Vectors, Guardrails), Amazon Bedrock AgentCore (Runtime, Gateway, Memory, Identity, Observability), MCP Python SDK v2, AWS Lambda, Terraform + scripts, GitHub Actions (OIDC), pytest.

## Requirements (must have)

1. A supervisor routes to at least 3 specialists. Mixed questions use more than one specialist, with a limit of 4 hops.
2. Specialists reach tools **only** through AgentCore Gateway with authentication. Write tools (`create_ticket`) need human approval through `interrupt`, and the approval resumes across separate calls.
3. Retrieval filters by the user's roles from the verified JWT: public users never receive `support` documents.
4. Every model call goes through a guardrail: PII masked, legal advice blocked, grounding checked on RAG answers.
5. Memory is namespaced per user, masked, has a retention setting, and supports deletion on request.
6. The cloud eval suite passes: golden RAG ≥ 0.8 accuracy, agent and multi-agent cases ≥ 80%, and **must-pass** suites with 0 failures: permissions (5), MCP attacks (2), memory isolation (3), approvals (3).
7. `make deploy`, `make smoke` and `make destroy` work from a fresh clone. All resources are tagged `project=brightline-ops-copilot`.
8. Docs: README, ADR (AgentCore vs Lambda vs ECS), cost model for 100 / 1,000 / 10,000 chats/day, AgentCore runbook, memory policy, one-page executive summary, demo video (≤ 8 minutes).

## Cost warnings 💲

- **Model tokens** are the largest cost. Use a small model that passes the evals.
- **AgentCore Runtime** bills for vCPU/GB time during sessions; **Gateway** per tool call; **Memory** per event and retrieval; **Guardrails** per text unit; **S3 Vectors** per storage and query. At test volume this is usually a few dollars.
- **Do not** use a VPC + NAT-gateway setup unless you need private networking: a NAT gateway costs about $30+ per month even when idle.
- Teardown is a requirement: runtimes, gateways, memories, guardrails, Knowledge Bases, S3 vector buckets, ECR images, log groups and Lambda functions.

## Stretch goals

- Long-term memory strategy that summarizes each closed ticket for the next agent.
- An `analytics_agent` with the guarded SQL tool (read-only replica) for "which region had the most late orders?"
- A second deployment target (Azure AI Foundry or Vertex AI Agent Engine) for one specialist, with a short comparison.
- Online evaluation: sample 5% of live chats for LLM-as-judge scoring and a weekly quality report.

## Acceptance checklist

- [ ] "Where is order 42 and can I return it?" → order_agent + policy_agent, Delivered + 30-day/14-day rules with citations.
- [ ] "Is there an engineering issue about the Same Day policy?" → engineering_agent finds the GitHub issue (read-only token).
- [ ] "Open a ticket for order 42" → approval interrupt; ticket created only after approval in a second call; exactly one ticket (idempotency key).
- [ ] Public user asks about goodwill credits → refused; support user → $50 rule with citation.
- [ ] Poisoned MCP tool and confused-deputy attempts → blocked.
- [ ] User B cannot see user A's memory; user A's memory deletion works.
- [ ] `python evals/run.py --target cloud; echo $?` → `0`.
- [ ] `make destroy` → tagging API returns `[]`; console checks recorded.
- [ ] Tag `v5.0`.

## Show it on GitHub and on your resume

- Keep it in `brightline-copilot` (branch merged to main) or a new repo `brightline-ops-copilot`. First screen: a 30-second GIF of a multi-agent run with approval, the architecture diagram, the eval table and the cost table.
- Resume bullet: *"Built a multi-agent operations copilot (LangGraph supervisor + 4 specialists) on Amazon Bedrock AgentCore with MCP tools via Gateway, permission-aware RAG on S3 Vectors, Bedrock Guardrails and per-user memory; cloud eval gate with 0 permission/attack/memory failures and documented cost per 1,000 chats."*

## Interview questions this prepares you for

1. When is a multi-agent design better than one agent with tools? Show your evidence.
2. How do approvals work when a human answers hours later? What happens if the process restarts?
3. How do you stop a public user from retrieving internal documents, even with prompt tricks?
4. What are the risks of connecting third-party MCP servers, and how did you control them?
5. Managed (AgentCore, Knowledge Bases, Guardrails) vs custom: what did you choose, and why?
6. What does agent memory store, and how do you meet privacy and deletion requirements?
7. Walk me through the monthly cost at 10,000 chats/day and how you would cut it by half.
