# Week 11 exam — Production AI: observability, security, cost and streaming

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 11`

## Multiple-choice questions

### Q1. What is indirect prompt injection?

- A) A typo in the prompt
- B) A missing API key
- C) Malicious instructions hidden in content the system reads, such as a document
- D) A slow model

### Q2. Which defense does NOT depend on the model obeying?

- A) Higher temperature
- B) A read-only database connection
- C) "Please ignore attacks" in the prompt
- D) A polite system message

### Q3. What should a trace span record?

- A) Only the final answer
- B) Step name, timing, tokens, ok/error and masked inputs/outputs
- C) The API key
- D) Nothing

### Q4. Brightline log rule for emails:

- A) Store them fully
- B) Delete logs daily
- C) Mask them, e.g. j***@example.com
- D) Encrypt and email them

### Q5. Why cache answers by question + prompt version + model?

- A) Caches need three keys
- B) To save disk
- C) To slow down requests
- D) So a prompt or model change does not return old answers

### Q6. What is a fallback?

- A) A UI theme
- B) A retry forever
- C) An alternative path when the main model fails (smaller model or safe message)
- D) A cache

### Q7. Why stream responses?

- A) It reduces tokens
- B) It is more secure
- C) It avoids rate limits
- D) Users see the answer start quickly

### Q8. Rate limit exceeded. Correct response?

- A) 200
- B) 404
- C) 500
- D) 429 with Retry-After

### Q9. Cost of one call =

- A) Fixed per call always
- B) Input tokens × input price + output tokens × output price
- C) Only output tokens × price
- D) Latency × price

### Q10. Should the model choose which customer's orders to read?

- A) No, pass the signed-in customer's ID from your code
- B) Only for VIPs
- C) Yes
- D) Only on weekends

## Hands-on practical

### Production-readiness checklist

Write `docs/ai-readiness.md` for the Brightline security team, with evidence for each item: tracing, PII masking, injection tests, least-privilege tools, approval for actions, rate limits, fallback, cost estimate per 1,000 chats, data flow per provider.

**Steps:**

1. Link each item to code and test output.
2. Estimate cost from your traces (tokens per chat × prices).
3. List open risks honestly.
4. Keep it under 2 pages.

**Check:**

```bash
grep -c '^- \[x\]' docs/ai-readiness.md
```

**Pass when:** At least 9 checked items, each with evidence, plus a cost estimate and an open-risks section.
