# Week 17 exam — Production AI: observability, security, cost and streaming

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 17`

## Multiple-choice questions

### Q1. What is indirect prompt injection?

- A) A typo in the prompt
- B) A slow model
- C) Malicious instructions hidden in content the system reads, such as a document
- D) A missing API key

### Q2. Which defense does NOT depend on the model obeying?

- A) A polite system message
- B) A read-only database connection
- C) "Please ignore attacks" in the prompt
- D) Higher temperature

### Q3. What should a trace span record?

- A) The API key
- B) Only the final answer
- C) Step name, timing, tokens, ok/error and masked inputs/outputs
- D) Nothing

### Q4. Brightline log rule for emails:

- A) Delete logs daily
- B) Store them fully
- C) Encrypt and email them
- D) Mask them, e.g. j***@example.com

### Q5. Why cache answers by question + prompt version + model?

- A) Caches need three keys
- B) To save disk
- C) To slow down requests
- D) So a prompt or model change does not return old answers

### Q6. What is a fallback?

- A) A UI theme
- B) An alternative path when the main model fails (smaller model or safe message)
- C) A retry forever
- D) A cache

### Q7. Why stream responses?

- A) It avoids rate limits
- B) It reduces tokens
- C) It is more secure
- D) Users see the answer start quickly

### Q8. Rate limit exceeded. Correct response?

- A) 404
- B) 429 with Retry-After
- C) 200
- D) 500

### Q9. Cost of one call =

- A) Latency × price
- B) Input tokens × input price + output tokens × output price
- C) Fixed per call always
- D) Only output tokens × price

### Q10. Should the model choose which customer's orders to read?

- A) No, pass the signed-in customer's ID from your code
- B) Yes
- C) Only for VIPs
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
