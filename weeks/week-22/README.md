# Week 22 — Production readiness: monitoring, auth, reliability and incidents

**Phase:** Phase 4 — Cloud and production delivery (weeks 19–23)  
**Dates:** Mon 26 Apr 2027 to Sun 02 May 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customers buy reliability. When your deployment breaks at 2 AM, the customer judges you by how fast you see it,
how well you fix it, and what you change afterwards. This week you add metrics and alarms, learn modern authentication
(OAuth 2.0, OIDC, JWT), apply reliability patterns, load-test your service, and practise incident response.

## Learning objectives

At the end of this week, you can:

- Write structured logs and create CloudWatch metrics and alarms.
- Explain OAuth 2.0, OpenID Connect, SSO and JWTs, and verify a JWT in FastAPI.
- Apply timeouts, retries, idempotency keys and circuit breakers.
- Load-test an API with Locust and read p50/p95 latency and error rates.
- Run an incident drill and write a blameless postmortem.

## Study content

### Monitoring and alerting

**Logs** tell you what happened. **Metrics** are numbers over time (requests, errors, latency p95, tokens, cost). **Traces** connect
the steps of one request. Alert on symptoms users feel (**error rate**, **latency**), not on every small event. Each alert needs
a runbook link. In AWS, **CloudWatch** stores logs and metrics, **metric filters** turn log lines into metrics, and **alarms** notify through SNS email.

### Authentication in enterprises

**OAuth 2.0** lets an app get limited access tokens on behalf of a user. **OpenID Connect (OIDC)** adds login: an **ID token** says who the
user is. **SSO** (single sign-on) lets employees use their company identity (Okta, Microsoft Entra ID, Google) everywhere. A **JWT** is a signed
token with claims (`sub`, `email`, `exp`, `aud`). Your API must verify the **signature**, **issuer**, **audience** and **expiry** before trusting it.

### Reliability patterns

**Timeouts** on every network call. **Retries** with backoff and jitter only for safe, temporary errors. **Idempotency keys**: the client sends
a unique key, and the server returns the same result for a repeated key (no double ticket). **Circuit breaker**: after many failures, stop calling
a dependency for a short time and use a fallback. **Graceful degradation**: give a useful reduced answer instead of an error.

### Load testing and SLOs

A **load test** sends many requests to find limits. Measure **throughput** (requests/second), **latency percentiles** (p50, p95, p99) and
**error rate**. An **SLO** (service level objective) is a target, for example "95% of chat requests start streaming in under 2 s, monthly".
Test against the SLO, not against a vague feeling. Never load-test a customer system without written approval.

### Incidents and postmortems

In an incident: **detect** (alarm), **triage** (impact, severity), **mitigate** first (roll back, turn off a feature), then **fix**.
Communicate on a fixed schedule. Afterwards write a **blameless postmortem**: timeline, impact, root cause, what went well, what went wrong,
and action items with owners and dates. Blameless means you fix systems, not people.

## Diagrams

### Alarm flow

```mermaid
flowchart LR
  APP["API logs (JSON)"] --> CW["CloudWatch Logs"]
  CW --> MF["Metric filter: level=ERROR"]
  MF --> M["Metric: ErrorCount"]
  M --> AL{"Alarm: > 5 in 5 min?"}
  AL -- yes --> SNS["SNS email to on-call"] --> RB["Runbook: 'High error rate'"]
```

### OIDC login with a JWT

```mermaid
sequenceDiagram
  participant U as User (browser)
  participant A as Copilot UI
  participant I as Identity provider (Okta / Entra ID)
  participant API as Copilot API
  U->>A: open app
  A->>I: redirect to login (OIDC)
  I-->>A: ID token + access token (JWT)
  A->>API: request + Authorization: Bearer <JWT>
  API->>API: verify signature (JWKS), iss, aud, exp
  API-->>A: 200 data for this user only
```

## Resources (free, official docs first)

- [Amazon CloudWatch: Metric filters](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/MonitoringLogData.html)
- [Amazon CloudWatch: Using alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html)
- [OAuth 2.0 simplified (oauth.net)](https://oauth.net/2/)
- [OpenID Connect explained (openid.net)](https://openid.net/developers/how-connect-works/)
- [PyJWT documentation](https://pyjwt.readthedocs.io/)
- [Locust documentation](https://docs.locust.io/)
- [Google SRE book: Postmortem culture](https://sre.google/sre-book/postmortem-culture/)
- [AWS Builders' Library: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Structured logs, metric filter and alarm | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Verify JWTs in FastAPI | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Reliability: idempotency key and circuit breaker | [labs/day-3.md](labs/day-3.md) |
| Thursday | Load test with Locust | [labs/day-4.md](labs/day-4.md) |
| Friday | Incident drill and postmortem | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 22` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
