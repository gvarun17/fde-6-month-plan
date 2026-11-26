# Week 16 exam — Production readiness: monitoring, auth, reliability and incidents

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 16`

## Multiple-choice questions

### Q1. Which alert is most useful?

- A) CPU above 10%
- B) Any log line
- C) Error rate above the SLO threshold, with a runbook link
- D) Disk at 1%

### Q2. What does OIDC add to OAuth 2.0?

- A) Payments
- B) Rate limits
- C) Authentication: an ID token that says who the user is
- D) Encryption at rest

### Q3. Which claims must an API check in a JWT?

- A) Nothing if HTTPS is used
- B) Signature, issuer, audience and expiry
- C) Only the header
- D) Only `sub`

### Q4. What is an idempotency key?

- A) A JWT claim
- B) A database index
- C) A client-sent unique key so repeated requests have one effect
- D) An API key

### Q5. What does a circuit breaker do?

- A) Encrypts traffic
- B) Restarts servers
- C) Retries forever
- D) Stops calling a failing dependency for a while and uses a fallback

### Q6. p95 latency of 300 ms means:

- A) 95% of requests take 300 ms or less
- B) 5% take 300 ms
- C) Average is 300 ms
- D) Max is 300 ms

### Q7. What is an SLO?

- A) A test framework
- B) A measurable reliability target
- C) A log format
- D) A legal contract with penalties

### Q8. In an incident, what comes first?

- A) Root-cause analysis
- B) Blaming someone
- C) Writing the postmortem
- D) Mitigate impact (e.g. roll back)

### Q9. A blameless postmortem focuses on:

- A) Systems and process improvements with owners
- B) Who made the mistake
- C) Hiding the incident
- D) Only the timeline

### Q10. Load-testing a customer's production system requires:

- A) Nothing
- B) Written approval and an agreed plan
- C) Night time only
- D) A bigger laptop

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
