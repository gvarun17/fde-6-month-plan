# Week 16 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**Which alert is most useful?** → Error rate above the SLO threshold, with a runbook link

Alert on user-visible symptoms.

### Q2 — Answer: C

**What does OIDC add to OAuth 2.0?** → Authentication: an ID token that says who the user is

OAuth is authorization; OIDC adds login.

### Q3 — Answer: B

**Which claims must an API check in a JWT?** → Signature, issuer, audience and expiry

All four are needed to trust a token.

### Q4 — Answer: C

**What is an idempotency key?** → A client-sent unique key so repeated requests have one effect

It prevents duplicates on retry.

### Q5 — Answer: D

**What does a circuit breaker do?** → Stops calling a failing dependency for a while and uses a fallback

It protects both sides from overload.

### Q6 — Answer: A

**p95 latency of 300 ms means:** → 95% of requests take 300 ms or less

Percentiles show tail latency.

### Q7 — Answer: B

**What is an SLO?** → A measurable reliability target

SLA = contract; SLO = internal target.

### Q8 — Answer: D

**In an incident, what comes first?** → Mitigate impact (e.g. roll back)

Stop the bleeding, then fix.

### Q9 — Answer: A

**A blameless postmortem focuses on:** → Systems and process improvements with owners

Blameless culture improves systems.

### Q10 — Answer: B

**Load-testing a customer's production system requires:** → Written approval and an agreed plan

Unapproved load tests can cause outages.

## Practical — how to grade it

Pass when each SLO is measurable from real data (not invented), and the runbook entries say what to check first.
