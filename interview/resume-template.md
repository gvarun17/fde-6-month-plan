# Resume template — Forward Deployed Engineer (one page)

Copy this file, fill it in, and export to PDF. Keep it to **one page**. Every project bullet has a number.

---

**FIRST LAST** · City, Country · Open to: US remote / relocation (state your work authorization honestly)
email@example.com · linkedin.com/in/you · github.com/you · portfolio link

### Summary
Engineer who builds and deploys AI integrations end to end: Python, REST APIs, data pipelines, RAG, multi-agent systems (LangGraph, MCP), and AWS (Bedrock, AgentCore) with Terraform and CI/CD. Customer-focused: discovery, scoping, demos and runbooks. AWS Certified AI Practitioner and Developer – Associate.

### Projects
**Multi-agent Operations Copilot on AWS** — LangGraph, Amazon Bedrock AgentCore, Knowledge Bases (S3 Vectors), Guardrails, MCP · [repo] · [demo]
- Supervisor + 4 specialist agents with human approval that survives restarts; tools only via an authenticated MCP gateway; permission-aware RAG and per-user memory.
- Cloud eval gate with 0 permission, attack and memory-isolation failures; cost model for 100–10,000 chats/day; one-command deploy and teardown.

**Brightline Support Copilot** — Python, FastAPI, Ollama/Bedrock, Chroma, MCP, Streamlit · [repo] · [demo]
- Built a RAG + tool-using agent copilot that answers policy questions with citations and looks up orders through a secured API; tickets are created only after human approval.
- Added an evaluation gate in CI (retrieval hit@3 ≥ 0.9, answer accuracy ≥ 0.8, 5/5 prompt-injection cases) and masked tracing of tokens, latency and cost.

**Copilot on AWS** — Terraform, GitHub Actions (OIDC), Lambda containers, API Gateway, DynamoDB, CloudWatch · [repo]
- Deployed with keyless CI/CD and least-privilege IAM. JWT auth, alarms and a budget; redeploy from zero in < 30 min, with documented cost per 1,000 chats.

**Brightline Integration Service** — FastAPI, PostgreSQL, pandas, Docker Compose · [repo] · [demo]
- Idempotent pipeline that cleans and loads 17k records, with HMAC-verified webhooks and data-quality reports; found a policy/data gap affecting 69% of Same Day orders.

**Account Health Report CLI** — Python, requests, pytest · [repo]
- Scores 1,000 accounts from CSV exports plus a live FX API (timeouts, retries); 10+ offline tests.

### Skills
**Languages:** Python, SQL, Bash · **Backend:** FastAPI, Pydantic, REST, webhooks, PostgreSQL · **AI:** LLM APIs, prompting, structured output, RAG, hybrid search, evals, agents, MCP · **Cloud/DevOps:** AWS (IAM, Lambda, API Gateway, DynamoDB, S3, Bedrock, CloudWatch), Docker, Terraform, GitHub Actions · **Practices:** testing, observability, security reviews, runbooks, discovery and scoping

### Certifications
AWS Certified Developer – Associate (DVA-C03), 2027 · AWS Certified AI Practitioner (AIF-C01), 2027

### Experience
**Role, Company** — dates · 1–2 bullets that show ownership, customers, or numbers (any field counts: customer service, operations, teaching)

### Education
Degree, School — year (or relevant courses)
