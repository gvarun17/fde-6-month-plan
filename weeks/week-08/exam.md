# Week 08 exam — Embeddings, vector search and RAG

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 8`

## Multiple-choice questions

### Q1. What is an embedding?

- A) A database index
- B) A vector of numbers that represents meaning
- C) A prompt template
- D) A compressed file

### Q2. Cosine similarity of 1 means:

- A) Opposite meaning
- B) An error
- C) Unrelated
- D) Same direction (very similar)

### Q3. Why keep metadata with chunks?

- A) It is required by Python
- B) To cite sources and filter results
- C) To speed up the LLM
- D) To make vectors smaller

### Q4. Chunks that are too large cause:

- A) Better precision always
- B) Less exact retrieval and higher prompt cost
- C) No effect
- D) Smaller vectors

### Q5. Can you embed documents with model A and queries with model B?

- A) No, use the same embedding model for both
- B) Only on Sundays
- C) Yes, always
- D) Only with Chroma

### Q6. The right chunk is not in the top-k. This is a:

- A) Network failure
- B) Retrieval failure
- C) Generation failure
- D) Token failure

### Q7. What must the RAG system prompt include?

- A) Use only the context, cite sources, say I don't know when unsure
- B) Only the question
- C) The API key
- D) A joke

### Q8. What is pgvector?

- A) A Python plotting library
- B) An LLM
- C) A PostgreSQL extension for vector search
- D) A Docker image only

### Q9. Why refuse in code when the best match is weak?

- A) It is required by Chroma
- B) To improve embeddings
- C) To make answers longer
- D) To save tokens and avoid guessing

### Q10. What does `upsert` in Chroma do on a re-run?

- A) Inserts new IDs and updates existing IDs
- B) Deletes the collection
- C) Duplicates chunks
- D) Fails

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
