# Week 23 — Capstone 5: Multi-agent Operations Copilot on AWS

**Phase:** Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)  
**Dates:** Mon 03 May 2027 to Sun 09 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

This capstone shows the most advanced work in your portfolio: a multi-agent system that runs on a managed agent platform
inside the customer's cloud, uses governed tools, managed RAG with permissions, guardrails and memory, and proves its quality
and cost. It is the kind of system senior FDEs deliver, and it gives you strong stories for system-design and deep-dive interviews.
See `capstones/capstone-5/README.md`.

## Learning objectives

At the end of this week, you can:

- Integrate LangGraph multi-agent orchestration with AgentCore Runtime, Gateway and Memory.
- Combine Bedrock Knowledge Bases (S3 Vectors) or pgvector retrieval with permission filters and Guardrails.
- Extend the eval suite with multi-agent, permission, MCP and memory cases, and run it against the cloud deployment.
- Produce a cost model and an architecture decision record for the customer.
- Deliver a demo and tear everything down reproducibly.

## Study content

### Putting it together

Start from the Capstone 3 copilot and the week 18–22 parts. Keep interfaces stable: the supervisor graph calls specialists; specialists call tools
only through the Gateway; retrieval goes through one function with a role filter; all model calls go through one client with guardrails;
memory reads and writes go through one module. Stable interfaces let you swap managed and custom parts.

### Infrastructure as code for agent platforms

Some AgentCore resources may not yet be supported by every Terraform provider version. Use Terraform where it is supported, and the
toolkit/CLI or SDK scripts for the rest, but keep **every** step in scripts in Git (`make deploy`, `make destroy`). Tag everything.
Document which tool creates which resource.

### Evaluation in the cloud

Run the same eval suite against the deployed agent, not only locally. Add cases for: multi-agent hand-offs, approvals that resume across calls,
permission leaks, MCP poisoning, memory isolation, and guardrail behavior. Track p95 latency and cost per case. Your eval report is the
evidence a customer's go/no-go meeting needs.

### Executive summary

Senior stakeholders read one page: the business problem, what the system does, results (accuracy, time saved, handover rate), risks and controls,
monthly cost at 3 traffic levels, and the next step. Write it last, after the numbers are final.

## Diagrams

### Capstone 5 architecture

```mermaid
flowchart LR
  UI["Support UI (Streamlit) + JWT"] --> RT["AgentCore Runtime: LangGraph supervisor"]
  RT --> PA["policy_agent"]
  RT --> OA["order_agent"]
  RT --> TA["ticket_agent (interrupt → approval)"]
  PA --> RAG["Retrieval: KB (S3 Vectors) or pgvector + rerank, role filter"]
  OA --> GW["AgentCore Gateway (MCP)"]
  TA --> GW
  GW --> L["Lambda tools → Integration Service"]
  GW --> MCP["brightline-orders MCP"]
  RT --> MEM["AgentCore Memory (per-user)"]
  RT --> BR["Bedrock model + Guardrail"]
  RT --> OBS["CloudWatch traces + alarms"]
  EV["Eval suite (cloud)"] --> RT
```

### Go/no-go evidence

```mermaid
flowchart TD
  E1["Eval report: accuracy, attacks, permissions, memory"] --> D{"Go / no-go"}
  E2["Cost model: 3 traffic levels"] --> D
  E3["Security review: IAM, data flow, guardrails"] --> D
  E4["Runbook + teardown proof"] --> D
  D -- go --> P["Pilot with 5 agents"]
  D -- no-go --> F["Fix top 3 gaps"]
```

## Resources (free, official docs first)

- [Capstone 5 brief](../../capstones/capstone-5/README.md)
- [Amazon Bedrock AgentCore developer guide](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [AWS Well-Architected: Generative AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html)
- [AWS Pricing Calculator](https://calculator.aws/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Integrate the multi-agent system | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Deploy with scripts and IaC | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Cloud eval suite | [labs/day-3.md](labs/day-3.md) |
| Thursday | Cost model, ADR and executive summary | [labs/day-4.md](labs/day-4.md) |
| Friday | Demo, publish and tear down | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 23` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
