# Week 08 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**What is an embedding?** → A vector of numbers that represents meaning

Similar meanings give nearby vectors.

### Q2 — Answer: D

**Cosine similarity of 1 means:** → Same direction (very similar)

1 = same direction, 0 = orthogonal.

### Q3 — Answer: B

**Why keep metadata with chunks?** → To cite sources and filter results

Metadata (doc, section) enables citations and filters.

### Q4 — Answer: B

**Chunks that are too large cause:** → Less exact retrieval and higher prompt cost

Big chunks mix many topics.

### Q5 — Answer: A

**Can you embed documents with model A and queries with model B?** → No, use the same embedding model for both

Vectors from different models are not comparable.

### Q6 — Answer: B

**The right chunk is not in the top-k. This is a:** → Retrieval failure

The model never saw the needed text.

### Q7 — Answer: A

**What must the RAG system prompt include?** → Use only the context, cite sources, say I don't know when unsure

These rules reduce hallucinations.

### Q8 — Answer: C

**What is pgvector?** → A PostgreSQL extension for vector search

It adds vector types and similarity search to PostgreSQL.

### Q9 — Answer: D

**Why refuse in code when the best match is weak?** → To save tokens and avoid guessing

No relevant context means no grounded answer.

### Q10 — Answer: A

**What does `upsert` in Chroma do on a re-run?** → Inserts new IDs and updates existing IDs

Stable IDs make indexing idempotent.

## Practical — how to grade it

Grade with the `answer_contains` values in data/kb_eval.jsonl (case-insensitive). Example: Sunday → 'closed' with [support-hours-and-escalation.md].
