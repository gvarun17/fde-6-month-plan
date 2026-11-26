# Roadmap and 26-week timeline

Start: **Mon 30 Nov 2026**. End: **Sun 30 May 2027**. Load: 4 h each weekday + 6 h on Saturday and Sunday ≈ **32 h/week**.

**Weeks 1–6 are intensive:** they hold the old 12-week foundations and backend content, so expect about 40 hours per week (use Sunday for overflow).

Weeks 4 and 5 include Christmas and New Year. If you take days off, use the Sunday catch-up time or move the whole plan by one week.

## Technologies in learning order

### Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)

| Technology | Why the job needs it |
|---|---|
| Linux terminal and shell | FDEs work on customer servers and containers that have only a terminal. |
| Git and GitHub, Markdown and Mermaid | Every change is versioned and reviewed; GitHub is also your portfolio. |
| Python (core, data structures, functions, files, packaging, venv, pytest, logging, argparse) | The main language in FDE postings; tools you hand over must be tested. |
| HTTP, REST, JSON, auth, requests | Integration with customer systems happens through APIs. |
| SQL (SQLite, PostgreSQL): joins, CTEs, window functions, indexes | You answer customer questions and verify integrations with SQL. |
| FastAPI, Pydantic, Docker, Docker Compose | You build and ship the service layer between product and customer. |
| pandas, data-quality checks, idempotent loads, webhooks (HMAC), 12-factor config, runbooks | Customer data is messy; deliveries are handed over. |

### Phase 2 — LLM and agent engineering (weeks 7–12)

| Technology | Why the job needs it |
|---|---|
| LLM fundamentals, prompting, structured output (Ollama, OpenAI-compatible APIs, Gemini, Bedrock) | Most FDE roles now deploy AI. |
| Embeddings, vector search (Chroma), RAG | Customers want answers from their own documents. |
| Evaluation: golden sets, hit rate, MRR, LLM-as-judge, hybrid search | You must prove quality to the customer. |
| Tool calling, agents, human-in-the-loop, MCP basics | AI that takes safe actions in customer systems. |
| Observability, prompt-injection defense, PII masking, caching, streaming, design docs | Security and reliability reviews decide go/no-go. |

### Phase 3 — Cloud and production delivery (weeks 13–17)

| Technology | Why the job needs it |
|---|---|
| AWS IAM, CLI, S3, EC2, budgets | Safe work inside a customer's cloud account. |
| Lambda, API Gateway, DynamoDB, Bedrock basics | Managed services keep deployments cheap and simple. |
| Terraform, GitHub Actions, GHCR/ECR, OIDC, SSM Parameter Store | Repeatable, reviewable deploys with no stored keys. |
| CloudWatch, OAuth 2.0/OIDC/JWT, reliability patterns, Locust, postmortems | Production readiness and incident handling. |

### Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)

| Technology | Why the job needs it |
|---|---|
| LangGraph: state graphs, checkpoints, interrupts, supervisor multi-agent | Long-running, resumable agents with human approval. |
| Advanced RAG: pgvector, PDF parsing, reranking, query rewriting, permission-aware retrieval | Enterprise knowledge is large, messy and access-controlled. |
| MCP in depth: Streamable HTTP, auth and scopes, SaaS wrappers, multi-server agents, MCP security | Customers connect agents to many systems. |
| Bedrock Converse tool use, Knowledge Bases with S3 Vectors, Guardrails | Managed AI inside the customer's AWS account. |
| AgentCore Runtime, Gateway, Memory, Identity; Azure AI Foundry and Vertex AI mapping | Production agent platforms on any customer cloud. |

### Phase 5 — FDE craft and job readiness (weeks 24–26)

| Technology | Why the job needs it |
|---|---|
| Discovery, scoping, acceptance criteria, decomposition | The case-study round and the real job. |
| Debugging unfamiliar codebases, stakeholder communication | Customer environments are always new. |
| Interview preparation: coding patterns, system design, STAR | Get the offer. |

## Gantt chart

```mermaid
gantt
  title FDE 6-month plan
  dateFormat YYYY-MM-DD
  axisFormat %b %d
  section Phase 1
  W01 Terminal files Git and GitHub :w1, 2026-11-30, 7d
  W02 Python :w2, 2026-12-07, 7d
  W03 Python packages and tests HTTP APIs an :crit, w3, 2026-12-14, 7d
  W04 SQL :w4, 2026-12-21, 7d
  W05 Backend APIs with FastAPI and Docker :w5, 2026-12-28, 7d
  W06 Data integration pipelines and Capston :crit, w6, 2027-01-04, 7d
  section Phase 2
  W07 LLM fundamentals :w7, 2027-01-11, 7d
  W08 Embeddings vector search and RAG :w8, 2027-01-18, 7d
  W09 RAG quality and evaluation :w9, 2027-01-25, 7d
  W10 Tool use agents and MCP :w10, 2027-02-01, 7d
  W11 Production AI :w11, 2027-02-08, 7d
  W12 Capstone 3 :crit, w12, 2027-02-15, 7d
  section Phase 3
  W13 AWS foundations :w13, 2027-02-22, 7d
  W14 Serverless and AI on AWS and AWS AI Pr :crit, w14, 2027-03-01, 7d
  W15 Infrastructure as code and CI/CD :w15, 2027-03-08, 7d
  W16 Production readiness :w16, 2027-03-15, 7d
  W17 Capstone 4 :crit, w17, 2027-03-22, 7d
  section Phase 4
  W18 Agent orchestration with LangGraph :w18, 2027-03-29, 7d
  W19 Advanced RAG :w19, 2027-04-05, 7d
  W20 MCP in depth :w20, 2027-04-12, 7d
  W21 Cloud AI on AWS I :w21, 2027-04-19, 7d
  W22 Cloud AI on AWS II :w22, 2027-04-26, 7d
  W23 Capstone 5 :crit, w23, 2027-05-03, 7d
  section Phase 5
  W24 FDE craft :crit, w24, 2027-05-10, 7d
  W25 Interview readiness I :w25, 2027-05-17, 7d
  W26 Interview readiness II :w26, 2027-05-24, 7d
  section Milestones
  Capstone 1 :milestone, 2026-12-20, 0d
  Capstone 2 :milestone, 2027-01-10, 0d
  Capstone 3 :milestone, 2027-02-21, 0d
  AIF-C01 exam (Sun) :milestone, 2027-03-07, 0d
  Capstone 4 :milestone, 2027-03-28, 0d
  Capstone 5 :milestone, 2027-05-09, 0d
  DVA-C03 exam (Sun) :milestone, 2027-05-16, 0d
```

## Week-by-week

| Week | Dates | Phase | Topic | Milestone |
|---|---|---|---|---|
| [01](../weeks/week-01/README.md) | 30 Nov – 06 Dec 2026 | Phase 1 | Terminal, files, Git and GitHub |  |
| [02](../weeks/week-02/README.md) | 07 Dec – 13 Dec 2026 | Phase 1 | Python: basics, data structures, functions and files |  |
| [03](../weeks/week-03/README.md) | 14 Dec – 20 Dec 2026 | Phase 1 | Python packages and tests, HTTP APIs, and Capstone 1 | Capstone 1 |
| [04](../weeks/week-04/README.md) | 21 Dec – 27 Dec 2026 | Phase 1 | SQL: queries, joins, CTEs and window functions |  |
| [05](../weeks/week-05/README.md) | 28 Dec – 03 Jan 2027 | Phase 1 | Backend APIs with FastAPI, and Docker |  |
| [06](../weeks/week-06/README.md) | 04 Jan – 10 Jan 2027 | Phase 1 | Data integration pipelines and Capstone 2 | Capstone 2 |
| [07](../weeks/week-07/README.md) | 11 Jan – 17 Jan 2027 | Phase 2 | LLM fundamentals: models, prompts and structured output |  |
| [08](../weeks/week-08/README.md) | 18 Jan – 24 Jan 2027 | Phase 2 | Embeddings, vector search and RAG |  |
| [09](../weeks/week-09/README.md) | 25 Jan – 31 Jan 2027 | Phase 2 | RAG quality and evaluation |  |
| [10](../weeks/week-10/README.md) | 01 Feb – 07 Feb 2027 | Phase 2 | Tool use, agents and MCP |  |
| [11](../weeks/week-11/README.md) | 08 Feb – 14 Feb 2027 | Phase 2 | Production AI: observability, security, cost and streaming |  |
| [12](../weeks/week-12/README.md) | 15 Feb – 21 Feb 2027 | Phase 2 | Capstone 3: the Brightline Support Copilot | Capstone 3 |
| [13](../weeks/week-13/README.md) | 22 Feb – 28 Feb 2027 | Phase 3 | AWS foundations: accounts, IAM, CLI, S3 and EC2 |  |
| [14](../weeks/week-14/README.md) | 01 Mar – 07 Mar 2027 | Phase 3 | Serverless and AI on AWS (+ AWS AI Practitioner exam) | AIF-C01 exam (Sun) |
| [15](../weeks/week-15/README.md) | 08 Mar – 14 Mar 2027 | Phase 3 | Infrastructure as code and CI/CD |  |
| [16](../weeks/week-16/README.md) | 15 Mar – 21 Mar 2027 | Phase 3 | Production readiness: monitoring, auth, reliability and incidents |  |
| [17](../weeks/week-17/README.md) | 22 Mar – 28 Mar 2027 | Phase 3 | Capstone 4: deploy the copilot to AWS | Capstone 4 |
| [18](../weeks/week-18/README.md) | 29 Mar – 04 Apr 2027 | Phase 4 | Agent orchestration with LangGraph: state, checkpoints and multi-agent systems |  |
| [19](../weeks/week-19/README.md) | 05 Apr – 11 Apr 2027 | Phase 4 | Advanced RAG: pgvector, reranking, document parsing and permissions |  |
| [20](../weeks/week-20/README.md) | 12 Apr – 18 Apr 2027 | Phase 4 | MCP in depth: remote servers, enterprise integrations and agent security |  |
| [21](../weeks/week-21/README.md) | 19 Apr – 25 Apr 2027 | Phase 4 | Cloud AI on AWS I: Bedrock models, Knowledge Bases and Guardrails |  |
| [22](../weeks/week-22/README.md) | 26 Apr – 02 May 2027 | Phase 4 | Cloud AI on AWS II: AgentCore, agent memory and multi-cloud AI |  |
| [23](../weeks/week-23/README.md) | 03 May – 09 May 2027 | Phase 4 | Capstone 5: Multi-agent Operations Copilot on AWS | Capstone 5 |
| [24](../weeks/week-24/README.md) | 10 May – 16 May 2027 | Phase 5 | FDE craft: discovery, scoping, delivery and debugging (+ AWS Developer Associate) | DVA-C03 exam (Sun) |
| [25](../weeks/week-25/README.md) | 17 May – 23 May 2027 | Phase 5 | Interview readiness I: resume, portfolio and technical rounds |  |
| [26](../weeks/week-26/README.md) | 24 May – 30 May 2027 | Phase 5 | Interview readiness II: decomposition, system design, behavioral and applications |  |

## Daily routine

| Day | Hours | What |
|---|---|---|
| Mon–Fri | 4 (about 5 in weeks 1–6) | ~1.5 h study content + ~2.5 h lab (Part A + Part B in weeks 1–6) |
| Saturday | 6 | Weekly exam (`python3 scripts/take_exam.py N`), hands-on practical, review wrong answers |
| Sunday | 6 | Catch-up, notes, capstone work, rest (keep at least 2 h free) |
