# Week 25 — Interview readiness I: resume, portfolio and technical rounds

**Phase:** Phase 5 — FDE craft and job readiness (weeks 24–26)  
**Dates:** Mon 17 May 2027 to Sun 23 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

You now have five capstones, two certifications and real FDE skills. This week you package them for hiring
managers and practise the technical rounds: coding, practical integration, SQL, and AI-assisted coding. Use the
material in `interview/`.

## Learning objectives

At the end of this week, you can:

- Write an FDE-focused one-page resume with measurable results.
- Polish GitHub and LinkedIn so a recruiter understands your work in 60 seconds.
- Solve common coding-interview patterns in Python within 25 minutes.
- Do a live integration exercise (API + data + tests) in 60 minutes.
- Use an AI coding assistant well in an interview: plan, verify, explain.

## Study content

### The FDE resume

One page. Top: name, links (GitHub, LinkedIn, portfolio), and a 2-line summary ("Builds and deploys AI integrations end to end: Python, APIs,
RAG/agents, AWS"). Then **Projects** (your capstones, with results: "eval gate: 95% retrieval hit rate; deploys in 8 min via OIDC CI/CD"),
**Skills** (grouped), **Certifications**, **Experience** and **Education**. Use action verbs and numbers. Use `interview/resume-template.md`.

### Portfolio that proves skill

Pin 5 repositories. Each README: one-sentence pitch, architecture diagram, demo video/GIF, quickstart, results (evals, cost), design decisions,
limits. Clean commit history, green CI badges, no secrets. Hiring managers spend about a minute per profile: make the first screen count.

### Coding interview patterns

Most problems use a few patterns: **hash maps** (count, look up), **two pointers**, **sliding window**, **stack**, **binary search**,
**BFS/DFS** on graphs and grids, **heap** (top k), **intervals** (sort and merge). Process: clarify → examples → brute force → better idea →
code → test with edge cases → complexity (Big-O). Talk while you think.

### Practical and AI-native rounds

Many FDE loops use **practical rounds**: "Here is an API and a CSV; build a service that ..." in 60–90 minutes, sometimes with AI coding
tools allowed. Interviewers watch: do you clarify, structure the code, handle errors, test, and **verify AI output** instead of trusting it?
Explain what the assistant generated and why you kept or changed it.

## Diagrams

### Coding interview process

```mermaid
flowchart LR
  A["Clarify + examples"] --> B["Brute force + Big-O"] --> C["Better approach"] --> D["Code"] --> E["Test edge cases"] --> F["Final Big-O + trade-offs"]
```

### Recruiter's 60-second scan

```mermaid
flowchart TD
  R["Resume summary"] --> G["GitHub pinned repos"]
  G --> RM["README first screen: pitch + diagram + demo"]
  RM --> CI["Green CI + tests"]
  CI --> DEC["Decision: interview?"]
```

## Resources (free, official docs first)

- [Interview material in this repo](../../interview/README.md)
- [NeetCode roadmap (free problem lists by pattern)](https://neetcode.io/roadmap)
- [LeetCode Top Interview 150](https://leetcode.com/studyplan/top-interview-150/)
- [Tech Interview Handbook (free)](https://www.techinterviewhandbook.org/)
- [GitHub Docs: Managing your profile README](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
- [Python: time complexity of built-in operations](https://wiki.python.org/moin/TimeComplexity)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Resume and LinkedIn | [labs/day-1.md](labs/day-1.md) |
| Tuesday | GitHub portfolio polish | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Coding patterns sprint | [labs/day-3.md](labs/day-3.md) |
| Thursday | Practical integration exercise (60 minutes) | [labs/day-4.md](labs/day-4.md) |
| Friday | AI-assisted coding round | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 25` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
