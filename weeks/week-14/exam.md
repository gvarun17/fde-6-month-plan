# Week 14 exam — Embeddings, vector search and RAG

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 14`

## Multiple-choice questions

### Q1. What is an embedding?

- A) A vector of numbers that represents meaning
- B) A database index
- C) A compressed file
- D) A prompt template

### Q2. Cosine similarity of 1 means:

- A) Same direction (very similar)
- B) An error
- C) Unrelated
- D) Opposite meaning

### Q3. Why keep metadata with chunks?

- A) To speed up the LLM
- B) To make vectors smaller
- C) To cite sources and filter results
- D) It is required by Python

### Q4. Chunks that are too large cause:

- A) Less exact retrieval and higher prompt cost
- B) No effect
- C) Smaller vectors
- D) Better precision always

### Q5. Can you embed documents with model A and queries with model B?

- A) No, use the same embedding model for both
- B) Only on Sundays
- C) Yes, always
- D) Only with Chroma

### Q6. The right chunk is not in the top-k. This is a:

- A) Generation failure
- B) Token failure
- C) Network failure
- D) Retrieval failure

### Q7. What must the RAG system prompt include?

- A) The API key
- B) Use only the context, cite sources, say I don't know when unsure
- C) A joke
- D) Only the question

### Q8. What is pgvector?

- A) A Docker image only
- B) A Python plotting library
- C) A PostgreSQL extension for vector search
- D) An LLM

### Q9. Why refuse in code when the best match is weak?

- A) To make answers longer
- B) To improve embeddings
- C) It is required by Chroma
- D) To save tokens and avoid guessing

### Q10. What does `upsert` in Chroma do on a re-run?

- A) Duplicates chunks
- B) Fails
- C) Inserts new IDs and updates existing IDs
- D) Deletes the collection

## Hands-on practical

### RAG CLI with sources

Build `ask.py` that answers a question from the Brightline KB with citations, prints the sources with distances, and refuses out-of-scope questions. Test with 10 questions (8 from `kb_eval.jsonl`, 2 out of scope).

**Steps:**

1. Reuse your index.
2. Print answer, then a 'Sources' list.
3. Log every run.
4. Write results in `rag_results.md`.

**Check:**

```bash
python ask.py "Is support open on Sunday?"
```

**Pass when:** At least 7 of 8 in-scope answers are correct with a correct citation, and both out-of-scope questions are refused.
