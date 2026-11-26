# Week 21 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: A

**What is the Bedrock Converse API?** → One message format for many models, with tool use and system prompts

Converse abstracts provider differences.

### Q2 — Answer: A

**In Converse tool use, when the model wants a tool, the stop reason is:** → tool_use

Your code runs the tool and returns a toolResult.

### Q3 — Answer: B

**What does a Bedrock Knowledge Base manage for you?** → Ingestion, chunking, embedding, vector storage and retrieval

It is managed RAG.

### Q4 — Answer: D

**Why choose S3 Vectors for a small pilot Knowledge Base?** → Low storage and query cost, no servers to manage

Pay per storage and query.

### Q5 — Answer: D

**`RetrieveAndGenerate` returns:** → An answer with citations to the source documents

`Retrieve` returns chunks only.

### Q6 — Answer: A

**Which Guardrails feature masks emails and phone numbers?** → Sensitive information filters

It can block or mask PII types.

### Q7 — Answer: A

**A contextual grounding check flags:** → Answers not supported by the provided sources

It reduces hallucinations in RAG.

### Q8 — Answer: B

**Can `ApplyGuardrail` check text from a non-Bedrock model?** → Yes, it evaluates any text you send

ApplyGuardrail is model-independent.

### Q9 — Answer: B

**A reason to keep custom retrieval instead of a Knowledge Base:** → You need full control of chunking, ranking and permission logic

Decide with evals and requirements.

### Q10 — Answer: B

**Before choosing a Bedrock model, you must check:** → Quality on your tasks, latency, price and regional availability

Availability and prices differ by region.

## Practical — how to grade it

Pass when: guardrails mask PII and block legal advice, at least 16/20 golden answers are correct, cost per 1,000 is computed from logged tokens, and clean-up is documented.
