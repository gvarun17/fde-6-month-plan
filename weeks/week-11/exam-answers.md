# Week 11 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**What is indirect prompt injection?** → Malicious instructions hidden in content the system reads, such as a document

The attacker never talks to the model directly.

### Q2 — Answer: B

**Which defense does NOT depend on the model obeying?** → A read-only database connection

Code-level limits work even when the model is fooled.

### Q3 — Answer: B

**What should a trace span record?** → Step name, timing, tokens, ok/error and masked inputs/outputs

Spans explain latency, cost and failures.

### Q4 — Answer: C

**Brightline log rule for emails:** → Mask them, e.g. j***@example.com

See data-retention.md.

### Q5 — Answer: D

**Why cache answers by question + prompt version + model?** → So a prompt or model change does not return old answers

Keys must change when behavior changes.

### Q6 — Answer: C

**What is a fallback?** → An alternative path when the main model fails (smaller model or safe message)

Graceful degradation keeps users informed.

### Q7 — Answer: D

**Why stream responses?** → Users see the answer start quickly

Time-to-first-token matters for user experience.

### Q8 — Answer: D

**Rate limit exceeded. Correct response?** → 429 with Retry-After

429 Too Many Requests.

### Q9 — Answer: B

**Cost of one call =** → Input tokens × input price + output tokens × output price

Most providers price input and output separately.

### Q10 — Answer: A

**Should the model choose which customer's orders to read?** → No, pass the signed-in customer's ID from your code

Authorization belongs in code, not in the model.

## Practical — how to grade it

Pass when each checklist item links to code or test output, the cost estimate shows the arithmetic, and risks are listed (e.g. small local model accuracy, judge reliability, policy gaps).
