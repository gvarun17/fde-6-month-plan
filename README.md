# Forward Deployed Engineer — zero to job-ready in 6 months

A complete, week-by-week program for a **total beginner** (no coding, no Linux, no cloud) who wants to become a
**Forward Deployed Engineer (FDE)** in the **US market (remote OK)**. It assumes **4 hours per weekday and 6 hours per weekend day (~32 h/week)**
and a budget of **₹40,000 (about US$450)**.

- **Chosen role:** Forward Deployed Engineer. **Backup role:** Implementation / Integration / Solutions Engineer at an AI or SaaS company. Why: [market-analysis.md](market-analysis.md)
- **Dates:** Mon 30 Nov 2026 → Sun 30 May 2027 (26 weeks)
- **Certifications:** AWS AI Practitioner **AIF-C01** (Sun 7 Mar 2027) and AWS Developer – Associate **DVA-C03** (Sun 16 May 2027). Details: [certifications.md](certifications.md)
- **Customer scenario:** every lab and capstone uses one fictional customer, **Brightline Office Supply** (`data/`), so you practise a real FDE engagement from first data export to a multi-agent system on AWS.

## Roadmap

```mermaid
flowchart LR
  P1["Phase 1 · W1–6 (intensive)<br/>Terminal, Git, Python, APIs, SQL, FastAPI, Docker, pipelines<br/>🏁 Capstone 1 (W3) · 🏁 Capstone 2 (W6)"]
  P2["Phase 2 · W7–12<br/>LLMs, RAG, evals, agents, MCP, AI security<br/>🏁 Capstone 3: Support Copilot"]
  P3["Phase 3 · W13–17<br/>AWS, serverless, Terraform, CI/CD, SRE<br/>🎓 AIF-C01 (W14) · 🏁 Capstone 4: Copilot on AWS"]
  P4["Phase 4 · W18–23<br/>LangGraph multi-agent, advanced RAG, MCP depth,<br/>Bedrock KB + Guardrails, AgentCore, multi-cloud<br/>🏁 Capstone 5: Multi-agent copilot on AgentCore"]
  P5["Phase 5 · W24–26<br/>Discovery, scoping, decomposition, interviews<br/>🎓 DVA-C03 (W24) · 🚀 Applications"]
  P1 --> P2 --> P3 --> P4 --> P5
```

**Weeks 1–6 are intensive.** They hold the original 12 weeks of foundations and backend work. Each lab day has a Part A and a Part B (about 5 hours), so expect about 40 hours per week; use Sunday for overflow.

Full technology list, Gantt chart and dates: [roadmap/timeline.md](roadmap/timeline.md).

## Repository layout

| Path | Contents |
|---|---|
| `PROMPT.md` | The prompt that generated this plan |
| `market-analysis.md` | Task 1: market research with sources and dates, role table, recommendation |
| `roadmap/timeline.md` | Technology list in learning order + 26-week timeline + Mermaid Gantt |
| `certifications.md` | Task 3: exam codes, costs, dates, study plans, what to skip |
| `weeks/week-01 … week-26/` | `README.md` (study content, diagrams, resources), `labs/day-1…5.md`, `exam.md`, `exam-answers.md` |
| `capstones/capstone-1 … 5/` | Task 4: project briefs with architecture, requirements, acceptance checklists |
| `interview/` | Task 5: resume template, profile checklist, 50 Q&A, 10 troubleshooting scenarios, 5 STAR answers, job strategy |
| `tracker/progress.md` | Checkbox tracker for every week, lab, exam and milestone |
| `scripts/take_exam.py` | Runs a weekly exam in the terminal, grades it, saves to `tracker/scores.csv` |
| `scripts/make_data.py`, `scripts/build_db.py` | Rebuild the Brightline data and the SQLite database |
| `data/` | Brightline CSVs, `kb/` (policy documents), `kb_eval.jsonl` (RAG golden set) |
| `solutions/` | Tested reference code for selected weeks (use only when stuck) |

## How to use this repository

1. **Week 1, day 3** shows how to unzip this repo into `~/fde/repo`. All labs assume this path.
2. Every weekday: read the week `README.md` (about 1.5 h), then do that day's lab (about 2.5 h). A lab is done when its **"Done when"** line is true.
3. Every Saturday: `python3 scripts/take_exam.py <week>` (pass mark 70%), then the hands-on practical in `exam.md`. Check `exam-answers.md` only after you finish.
4. Every Sunday: catch up, work on the capstone, tick `tracker/progress.md`, commit your notes, rest.
5. 💲 marks any lab step that can cost money. Labs that create cloud resources have **Clean-up** steps — always do them.
6. Explanations follow ASD-STE100 Simplified Technical English style: short sentences, one idea each.

```bash
python3 scripts/take_exam.py 7            # take week 7 exam
python3 scripts/take_exam.py 7 --review   # see answers after each question
python3 scripts/take_exam.py --scores     # show your score history
```

## Free / low-cost setup

| Need | Tool | Cost |
|---|---|---|
| Terminal | WSL Ubuntu (Windows) or macOS Terminal | Free |
| Editor | VS Code | Free |
| Code hosting | GitHub (public repos) | Free |
| Containers | Docker Desktop (free for personal use and small businesses) or Docker Engine | Free |
| Local LLMs | Ollama (`llama3.2:3b`, `qwen2.5:7b`, `nomic-embed-text`) — needs ~8–16 GB RAM | Free |
| Hosted LLM (optional) | Gemini API free tier · Amazon Bedrock (paid, cents) | Free / 💲 |
| Cloud | AWS Free plan: up to $200 credits for up to 6 months (create the account in week 13) | Free / 💲 |

## Data you will use

`data/` holds Brightline's 1,000 customers, 60 products, 5,000 orders (2024–2025), 10,124 order lines and 354 returns, plus an A/B test,
web sessions and a deliberately messy export. The data is synthetic and the same on every machine (`python3 scripts/make_data.py`).
`data/kb/` holds 8 policy documents, and `data/kb_eval.jsonl` holds 20 golden questions for RAG evaluation.
