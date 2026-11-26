# Week 22 exam — Production readiness: monitoring, auth, reliability and incidents

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 22`

## Multiple-choice questions

### Q1. Which alert is most useful?

- A) Any log line
- B) CPU above 10%
- C) Disk at 1%
- D) Error rate above the SLO threshold, with a runbook link

### Q2. What does OIDC add to OAuth 2.0?

- A) Authentication: an ID token that says who the user is
- B) Encryption at rest
- C) Rate limits
- D) Payments

### Q3. Which claims must an API check in a JWT?

- A) Only `sub`
- B) Signature, issuer, audience and expiry
- C) Nothing if HTTPS is used
- D) Only the header

### Q4. What is an idempotency key?

- A) A database index
- B) A client-sent unique key so repeated requests have one effect
- C) A JWT claim
- D) An API key

### Q5. What does a circuit breaker do?

- A) Restarts servers
- B) Stops calling a failing dependency for a while and uses a fallback
- C) Encrypts traffic
- D) Retries forever

### Q6. p95 latency of 300 ms means:

- A) Average is 300 ms
- B) 95% of requests take 300 ms or less
- C) 5% take 300 ms
- D) Max is 300 ms

### Q7. What is an SLO?

- A) A test framework
- B) A legal contract with penalties
- C) A measurable reliability target
- D) A log format

### Q8. In an incident, what comes first?

- A) Mitigate impact (e.g. roll back)
- B) Writing the postmortem
- C) Blaming someone
- D) Root-cause analysis

### Q9. A blameless postmortem focuses on:

- A) Only the timeline
- B) Systems and process improvements with owners
- C) Hiding the incident
- D) Who made the mistake

### Q10. Load-testing a customer's production system requires:

- A) Night time only
- B) A bigger laptop
- C) Written approval and an agreed plan
- D) Nothing

## Hands-on practical

### SLO dashboard and runbook entries

Define 3 SLOs for the copilot (availability, latency to first token, eval accuracy). For each, write how you measure it, the alert rule, and a runbook entry.

**Steps:**

1. Use your traces and CloudWatch where possible.
2. Add the alert for one SLO in AWS.
3. Link each alert to its runbook section.

**Check:**

```bash
grep -c '^### SLO' docs/slos.md
```

**Pass when:** 3 SLOs, each with measurement, alert and runbook link; at least one alert exists in AWS.
