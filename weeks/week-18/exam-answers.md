# Week 18 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**Why should copilot tools call the Orders API instead of the database directly?** → Reuse its auth, validation and contract; fewer direct DB credentials

One controlled interface is easier to secure and change.

### Q2 — Answer: C

**Streamlit is best for:** → Demos, pilots and internal tools

It is fast to build but limited for big front ends.

### Q3 — Answer: B

**What belongs in 'non-goals' in a design doc?** → Bugs

Non-goals prevent scope creep.

### Q4 — Answer: C

**Why show sources and steps in the UI?** → Users can verify answers and trust grows

Transparency supports adoption.

### Q5 — Answer: A

**A quality gate should:** → Fail (non-zero exit) when thresholds are missed

Automation needs a pass/fail signal.

### Q6 — Answer: B

**Which is a good pilot success metric?** → Answer accuracy on the golden set and handover rate

Metrics should match customer outcomes.

### Q7 — Answer: B

**RAG vs fine-tuning for policy answers that change monthly:** → RAG, because you update documents without retraining

RAG keeps knowledge in documents that you can update.

### Q8 — Answer: A

**What should happen when the copilot is not sure?** → Hand over to a human with a summary

This follows Brightline's escalation policy.

### Q9 — Answer: A

**Why include a cost table per provider?** → The customer must choose a provider with known cost

Cost drives architecture choices.

### Q10 — Answer: A

**A CISO asks where chat data goes. You answer with:** → The data-flow diagram, provider data terms, retention and masking rules

Security teams need specifics.

## Practical — how to grade it

All must-haves in the Capstone 3 brief must pass, including: eval gate exit 0, attack cases 5/5, approval before ticket creation, handover works, no full emails in logs.
