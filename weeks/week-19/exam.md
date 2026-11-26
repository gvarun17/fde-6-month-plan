# Week 19 exam — Advanced RAG: pgvector, reranking, document parsing and permissions

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 19`

## Multiple-choice questions

### Q1. What does pgvector add to PostgreSQL?

- A) An LLM
- B) A web UI
- C) A vector type, distance operators and vector indexes
- D) A new SQL dialect

### Q2. In pgvector, `<=>` is:

- A) Inner product
- B) Cosine distance
- C) Equality
- D) L2 distance

### Q3. Why store the page number with PDF chunks?

- A) To make vectors smaller
- B) It is required by pypdf
- C) For sorting only
- D) Citations can point to the exact page

### Q4. What does a cross-encoder reranker do?

- A) Splits documents
- B) Creates embeddings
- C) Scores each (question, chunk) pair together for precise relevance
- D) Encrypts data

### Q5. Typical rerank pattern:

- A) Retrieve ~20, rerank, keep ~3
- B) No retrieval
- C) Rerank all documents
- D) Retrieve 1, rerank 1

### Q6. Where must permission filtering happen?

- A) In the UI only
- B) In the prompt
- C) After the answer
- D) In retrieval (before text reaches the model)

### Q7. User roles for filtering should come from:

- A) The model's guess
- B) A cookie the user can edit
- C) The user's message
- D) The verified token (JWT)

### Q8. Why store a content hash per document?

- A) Security only
- B) It is a primary key requirement
- C) To compress text
- D) To skip unchanged documents during re-indexing

### Q9. You changed the embedding model. What must you do?

- A) Re-index everything with the new model
- B) Lower k
- C) Nothing
- D) Only new documents

### Q10. What does query rewriting cost?

- A) Disk space only
- B) Accuracy always drops
- C) Extra latency and tokens from an additional LLM call
- D) Nothing

## Hands-on practical

### Retrieval service with permissions

Expose your advanced retriever as `POST /retrieve` (FastAPI): input question, top_k; the user's roles come from the JWT. Output: chunks with doc, page, audience and score. Add tests for permissions, an empty result, and the reranker on/off flag.

**Steps:**

1. Reuse pgvector + BM25 + RRF + reranker.
2. Log every request with roles and returned doc IDs (masked user ID).
3. Return 401 for missing tokens.
4. Measure p95 latency for 50 requests.

**Check:**

```bash
pytest -q && python load_retrieve.py --n 50
```

**Pass when:** All tests pass, no cross-role leak in 50 requests, and p95 latency is reported.
