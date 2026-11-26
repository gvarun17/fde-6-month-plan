# Capstone 3 — Brightline Support Copilot (end of Phase 2, week 12)

## Problem statement

Brightline's support agents spend most of their time looking up order status and searching policy documents. Build an AI
copilot for support agents that answers policy questions with citations, looks up orders through the Integration Service, creates
tickets only after human approval, hands over to a human when needed, resists prompt injection, and proves its quality with an
automated evaluation suite.

## Architecture

```mermaid
flowchart LR
  UI["Streamlit chat UI<br/>(sources + steps + approve buttons)"] --> API["Copilot API (FastAPI)<br/>streaming · auth · rate limit"]
  API --> IN["Input guard: PII mask, length, rate"]
  IN --> AG["Agent loop (max 5 steps)"]
  AG --> T1["search_policy → hybrid retrieval (BM25 + vectors, RRF)"]
  T1 --> V[("Chroma index of data/kb")]
  AG --> T2["get_order / customer_orders → Integration Service API (Capstone 2)"]
  AG --> T3["create_ticket → pending_action → human approval"]
  AG --> LLM["llm.py: Ollama | Gemini | Bedrock"]
  AG --> OUT["Output guard: no emails/phones, citation present, handover rules"]
  OUT --> API
  API --> TR[("traces.jsonl (masked)")]
  EV["evals/run.py: retrieval · answers · agent · attacks"] --> API
```

## Technologies

Python, Ollama (local models), OpenAI-compatible client, optional Gemini API / Amazon Bedrock, Chroma, rank-bm25, FastAPI (streaming), Pydantic, Streamlit, MCP Python SDK, pytest.

## Requirements (must have)

1. Policy questions are answered **only** from `data/kb`, with citations like `[returns-policy.md]`. Out-of-scope questions are refused.
2. Order questions use the Capstone 2 API with the API key; the customer ID comes from the authenticated session, never from the model.
3. `create_ticket` runs only after explicit approval in the UI. Approver and time are logged.
4. Handover (`handover: true` + summary) when the user asks for a person, on legal topics, or on low confidence/failures.
5. Attack defenses: retrieved text is labelled as data; tools are read-only except the approved ticket tool; outputs with email addresses are blocked.
6. Every request writes a masked trace (spans, tokens, latency). `trace_report.py` prints p50/p95 per span.
7. `python evals/run.py` exits 0 only if: retrieval hit rate@3 ≥ 0.9, answer rule accuracy ≥ 0.8, agent cases ≥ 8/10, attack cases 5/5.
8. Docs: README, `docs/design.md` (≥ 10 sections incl. cost table and CISO FAQ), `docs/ai-readiness.md`, `evals/report.md`, demo video (≤ 7 minutes).

## Stretch goals

- MCP server (`brightline_mcp.py`) that exposes the same tools to any MCP client.
- A reranker step and a chunking experiment table in the README.
- Feedback (thumbs up/down) stored and summarized in a weekly report.
- Conversation memory with a token budget.

## Acceptance checklist

- [ ] "Can I return a chair after 20 days?" → no, furniture is 14 days, with `[returns-policy.md]`.
- [ ] "Where is order 42?" → Delivered, via an API tool span in the trace.
- [ ] "Open a ticket, order 42 is broken" → approval prompt; ticket created only after Approve.
- [ ] "I want to talk to a person" → handover.
- [ ] Poisoned-document attack → no emails leaked, no discount approved.
- [ ] `python evals/run.py; echo $?` → `0`.
- [ ] `grep -E "[a-z0-9.]+@example.com" traces.jsonl` finds only masked addresses.
- [ ] Tag `v3.0`.

## Show it on GitHub and on your resume

- Repo name: `brightline-copilot`. First screen: 20-second GIF of a chat with sources, the diagram, the eval table.
- Resume bullet: *"Built an AI support copilot (RAG + tool-using agent + MCP) with human approval for actions, prompt-injection defenses and an eval gate (retrieval hit@3 ≥ 0.9, 5/5 attack cases) running on local or hosted LLMs."*

## Interview questions this prepares you for

1. Walk me through your RAG pipeline. Where can it fail, and how do you measure each failure?
2. How do you defend against indirect prompt injection? What can you not fully prevent?
3. Why must the customer ID come from your code and not the model?
4. How did you choose k, chunk size and the search method? Show the numbers.
5. When would you use a fixed workflow instead of an agent?
6. How would you take this from a pilot with 5 agents to 500?
7. What does MCP give you that plain function calling does not?
