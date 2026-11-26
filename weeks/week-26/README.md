# Week 26 — Interview readiness II: decomposition, system design, behavioral and applications

**Phase:** Phase 5 — FDE craft and job readiness (weeks 24–26)  
**Dates:** Mon 24 May 2027 to Sun 30 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

The last week is about the rounds that decide FDE offers: decomposition, customer-focused system design and
behavioral questions about ownership and ambiguity. You also run a structured application campaign. Use
`interview/` (50 technical Q&A, 10 troubleshooting scenarios, 5 STAR answers, job strategy).

## Learning objectives

At the end of this week, you can:

- Answer the top technical questions in `interview/technical-questions.md` in 2 minutes each.
- Solve troubleshooting scenarios with a clear method.
- Design a customer AI system on a whiteboard in 45 minutes.
- Tell 5 STAR stories that show ownership, ambiguity, conflict, failure and impact.
- Launch a targeted application campaign and track it.

## Study content

### FDE system design

FDE system design starts from the **customer**: users, workflow, data sources, constraints (security, compliance, on-prem vs cloud), then the
system. Cover: data ingestion, the AI layer (RAG/agents/tools), integration points, auth and permissions, evaluation, monitoring, cost, rollout
and handover. Draw boxes and arrows; explain trade-offs; mention what you would build first.

### Behavioral rounds and STAR

**STAR** = Situation, Task, Action, Result. Keep each story under 2 minutes, focus on **your** actions, and end with a number or a clear
outcome plus what you learned. FDE interviewers ask about: ownership end to end, working with ambiguity, a difficult stakeholder,
a technical failure you fixed, and pushing back on a customer. Capstone work counts as real experience — say it honestly.

### Troubleshooting rounds

You get a symptom ("the copilot gives wrong answers since Monday"). Use a method: clarify impact and timeline → what changed (deploys, data,
model, config)? → check signals (logs, traces, evals) → isolate the layer (retrieval, generation, tools, infra) → test hypotheses → fix and
prevent. Say what you would check first and why.

### Application strategy

Target 3 groups: (1) **FDE / Forward Deployed / Applied AI Engineer** roles with new-grad or junior tracks, (2) **Solutions / Implementation /
Integration Engineer** roles at AI and SaaS companies (the backup path), (3) **AI Engineer** roles at small companies. Quality over volume:
tailor the resume summary, write a 4-line note, ask for referrals. Track everything in a sheet. See `interview/job-strategy.md`.

## Diagrams

### Customer AI system design checklist

```mermaid
flowchart TD
  U["Users + workflow"] --> D["Data sources + access"]
  D --> AI["AI layer: RAG / agents / tools"]
  AI --> I["Integrations (APIs, webhooks)"]
  I --> S["Security: auth, permissions, PII, injection"]
  S --> E["Evals + monitoring + cost"]
  E --> R["Rollout: pilot → expand → handover"]
```

### Application funnel (weekly targets)

```mermaid
flowchart LR
  A["Find 25 roles"] --> B["Tailor + apply 15"] --> C["Referral asks 10"] --> D["Recruiter screens"] --> E["Technical rounds"] --> F["Offer"]
```

## Resources (free, official docs first)

- [Interview material in this repo](../../interview/README.md)
- [Exponent: FDE interview guide](https://www.tryexponent.com/blog/forward-deployed-engineer-interview-the-definitive-2026-guide-fde)
- [System Design Primer (free)](https://github.com/donnemartin/system-design-primer)
- [Tech Interview Handbook: Behavioral interviews](https://www.techinterviewhandbook.org/behavioral-interview/)
- [Palantir careers (new-grad and FDSE tracks)](https://www.palantir.com/careers/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Technical Q&A drill | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Troubleshooting scenarios | [labs/day-2.md](labs/day-2.md) |
| Wednesday | System design mock | [labs/day-3.md](labs/day-3.md) |
| Thursday | Behavioral stories (STAR) | [labs/day-4.md](labs/day-4.md) |
| Friday | Launch the application campaign | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 26` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- After week 26: keep 2 hours per day for applications and interview practice, and 2 hours for one new improvement to a capstone per week. Interviewers love "what I shipped last week".
