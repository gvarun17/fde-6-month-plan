# Week 24 — FDE craft: discovery, scoping, delivery and debugging (+ AWS Developer Associate)

**Phase:** Phase 5 — FDE craft and job readiness (weeks 24–26)  
**Dates:** Mon 10 May 2027 to Sun 16 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Hiring data shows that FDE roles test more than code: they test how you work with customers. You must turn a
vague problem into a clear scope, find the real stakeholders, write plans that people sign, debug systems you did not
build, and keep trust when things go wrong. FDE interviews include a **decomposition** (case) round for exactly this.
You also take the AWS Certified Developer – Associate exam this week.

## Learning objectives

At the end of this week, you can:

- Run a discovery conversation and write a problem statement with success metrics.
- Write a scoping document with requirements, acceptance criteria, risks and a plan.
- Use a decomposition framework to break down an ambiguous problem in 30 minutes.
- Debug an unfamiliar codebase methodically.
- Communicate status, bad news and trade-offs clearly to technical and business people.
- Pass the DVA-C03 practice exam and sit the real exam.

## Study content

### What FDEs actually do

An FDE sits between the customer and the product. Typical week: discovery calls, building integrations and custom workflows in the customer's
environment, debugging their data and systems, demos to users and executives, and feedback to the product team ("five customers need X").
Success is measured by **customer outcomes** (time saved, tickets resolved, revenue), not by lines of code.

### Discovery

**Discovery** finds the real problem. Ask open questions: "Walk me through how this works today." "What happens when it goes wrong?"
"How do you measure success?" "Who else is affected?" "What did you try before?" Listen more than you talk. Separate **symptoms** from
**causes**. Write a **problem statement**: who has the problem, what it costs, and how you will measure improvement.

### Scoping and acceptance criteria

A **scoping doc** states goals, non-goals, requirements (must/should/could), **acceptance criteria** ("Given an order ID, the copilot returns
status and ship date in under 3 s for 95% of requests"), dependencies (access, data, people), risks, timeline and owners. Get written agreement.
**Change requests** go through the same doc; this protects both sides from silent scope creep.

### Decomposition interviews

A decomposition round gives a vague prompt ("A hospital wants to reduce no-show appointments with AI"). A good structure:
**1. Clarify** goal, users and constraints. **2. Map** the current process and data. **3. Break down** into sub-problems.
**4. Prioritize** by value and effort; pick an MVP. **5. Design** data flow and architecture. **6. Risks**, metrics and rollout.
Think aloud, state assumptions, and ask the interviewer questions as if they were the customer.

### Debugging unfamiliar systems

Method: **reproduce** the problem → read the **logs** and the error → **form a hypothesis** → find the code path (search for the error message,
follow the request from the entry point) → **test** the hypothesis with the smallest change → fix → add a test → write down what you learned.
In customer environments you often have limited access: ask early for logs, read-only DB access and a test account.

### Communication

Status updates: what is done, what is next, what is blocked, risks — short and regular. Bad news: early, with impact and a plan.
Explain trade-offs in the customer's terms (time, cost, risk), not in tool names. Write things down after every meeting.
Say "I don't know yet; I will find out by Thursday" instead of guessing.

## Diagrams

### FDE engagement lifecycle

```mermaid
flowchart LR
  D["Discovery"] --> S["Scope + acceptance criteria"] --> B["Build in customer env"] --> P["Pilot with users"]
  P --> M["Measure outcomes"] --> E["Expand / handover"]
  M -.->|"feedback"| PR["Product team"]
  B -.->|"blockers, access"| S
```

### Decomposition framework (30 minutes)

```mermaid
flowchart TD
  A["1. Clarify (5 min): goal, users, constraints"] --> B["2. Current process + data (5 min)"]
  B --> C["3. Sub-problems (5 min)"] --> D["4. Prioritize, pick MVP (5 min)"]
  D --> E["5. Architecture + data flow (5 min)"] --> F["6. Risks, metrics, rollout (5 min)"]
```

## Resources (free, official docs first)

- [Exponent: Forward Deployed Engineer interview guide](https://www.tryexponent.com/blog/forward-deployed-engineer-interview-the-definitive-2026-guide-fde)
- [Palantir blog: A Day in the Life of a Palantir Forward Deployed Software Engineer](https://blog.palantir.com/a-day-in-the-life-of-a-palantir-forward-deployed-software-engineer-45ef2de257b1)
- [The Mom Test (discovery questions) — summary site](https://www.momtestbook.com/)
- [Google SRE: Effective troubleshooting](https://sre.google/sre-book/effective-troubleshooting/)
- [AWS Certified Developer – Associate](https://aws.amazon.com/certification/certified-developer-associate/)
- [AWS Skill Builder: Developer Associate exam prep (free plan)](https://skillbuilder.aws/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Discovery role-play | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Scoping document | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Debug an unfamiliar codebase | [labs/day-3.md](labs/day-3.md) |
| Thursday | Decomposition practice (timed) | [labs/day-4.md](labs/day-4.md) |
| Friday | DVA-C03 final preparation | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 24` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Certification:** AWS Certified Developer – Associate (DVA-C03) on Sunday of this week.
- DVA-C02 ended on 30 November 2026. Make sure all study material is for **DVA-C03**.
