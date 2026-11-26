# Week 19 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**What does pgvector add to PostgreSQL?** → A vector type, distance operators and vector indexes

You can search vectors with SQL.

### Q2 — Answer: B

**In pgvector, `<=>` is:** → Cosine distance

Use it with vector_cosine_ops indexes.

### Q3 — Answer: D

**Why store the page number with PDF chunks?** → Citations can point to the exact page

Users can check the source quickly.

### Q4 — Answer: C

**What does a cross-encoder reranker do?** → Scores each (question, chunk) pair together for precise relevance

It is slower but more precise than vector similarity.

### Q5 — Answer: A

**Typical rerank pattern:** → Retrieve ~20, rerank, keep ~3

Rerankers work on a small candidate set.

### Q6 — Answer: D

**Where must permission filtering happen?** → In retrieval (before text reaches the model)

Once the model sees the text, it can leak.

### Q7 — Answer: D

**User roles for filtering should come from:** → The verified token (JWT)

Authorization data must be trusted.

### Q8 — Answer: D

**Why store a content hash per document?** → To skip unchanged documents during re-indexing

It saves embedding cost and time.

### Q9 — Answer: A

**You changed the embedding model. What must you do?** → Re-index everything with the new model

Old and new vectors are not comparable.

### Q10 — Answer: C

**What does query rewriting cost?** → Extra latency and tokens from an additional LLM call

Measure it like any other change.

## Practical — how to grade it

Must-pass: a public token never receives `audience=support` chunks. Report p95 honestly; the reranker usually adds tens to hundreds of ms on CPU.
