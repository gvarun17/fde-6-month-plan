# Week 18 — Capstone 3: the Brightline Support Copilot

**Phase:** Phase 3 — LLM and agent engineering (weeks 13–18)  
**Dates:** Mon 29 Mar 2027 to Sun 04 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

This capstone is the centre of your FDE portfolio: an AI copilot that answers from the customer's
policies, looks up their orders with safe tools, hands over to humans, and proves its quality with evals.
It is the kind of project FDEs deliver in their first months at AI companies. See `capstones/capstone-3/README.md`.

## Learning objectives

At the end of this week, you can:

- Integrate RAG, tools, guardrails and tracing into one service.
- Build a simple chat UI with Streamlit for demos.
- Run the full eval suite (retrieval, answers, agent, attacks) as a quality gate.
- Write a customer-facing design document with trade-offs.
- Deliver a 7-minute demo with metrics.

## Study content

### System integration

Integration is where parts meet: the API calls the agent; the agent calls retrieval and tools; tools call the Orders API from
Capstone 2; everything writes traces. Define clear **interfaces** (function signatures, JSON schemas) between parts and test each
interface. Keep configuration (provider, model, thresholds) in settings.

### Demo UIs with Streamlit

**Streamlit** turns a Python script into a web app: `st.chat_input`, `st.chat_message`, `st.write`. It is ideal for demos and pilots,
not for large production front ends. Show sources and the tool steps in an expander so users see *why* the copilot answered.

### Design documents

A **design doc** explains a system before or while you build it: context and goals, non-goals, architecture, data flow, security,
alternatives considered (and why not), risks, rollout plan and success metrics. FDEs write these for customers; interviewers ask about them.

### Pilot metrics

Agree on **success metrics** with the customer before the pilot: answer accuracy on the golden set, handover rate, time to first answer,
cost per chat, and user feedback (thumbs up/down). Report them weekly. A pilot without metrics cannot become a contract.

## Diagrams

### Capstone 3 architecture

```mermaid
flowchart LR
  U["Support agent (Streamlit UI)"] --> API["Copilot API (FastAPI, streaming)"]
  API --> G1["input checks + PII mask"]
  G1 --> AG["Agent loop (max 5 steps)"]
  AG --> RAG["search_policy → Chroma (hybrid)"]
  AG --> T1["get_order / customer_orders → Orders API (Capstone 2)"]
  AG --> T2["create_ticket (approval)"]
  AG --> LLM["LLM provider (Ollama / Gemini / Bedrock)"]
  AG --> G2["output checks"]
  G2 --> API
  API --> TR[("traces.jsonl")]
  E["eval suite (make eval)"] --> API
```

### Rollout plan

```mermaid
flowchart LR
  A["Internal demo"] --> B["Pilot: 5 support agents, 2 weeks"] --> C["Review metrics with customer"] --> D{"Targets met?"}
  D -- yes --> E["Wider rollout"]
  D -- no --> F["Fix top issues, repeat pilot"] --> B
```

## Resources (free, official docs first)

- [Streamlit: Build a basic LLM chat app](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps)
- [Google: Design docs at Google (industry example)](https://www.industrialempathy.com/posts/design-docs-at-google/)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Capstone 3 brief](../../capstones/capstone-3/README.md)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Assemble the copilot service | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Streamlit chat UI | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Full eval suite as a quality gate | [labs/day-3.md](labs/day-3.md) |
| Thursday | Design document | [labs/day-4.md](labs/day-4.md) |
| Friday | Demo and publish | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 18` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
