# Week 21 exam — Cloud AI on AWS I: Bedrock models, Knowledge Bases and Guardrails

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 21`

## Multiple-choice questions

### Q1. What is the Bedrock Converse API?

- A) One message format for many models, with tool use and system prompts
- B) A chat UI
- C) A billing tool
- D) A vector store

### Q2. In Converse tool use, when the model wants a tool, the stop reason is:

- A) tool_use
- B) end_turn
- C) guardrail
- D) max_tokens

### Q3. What does a Bedrock Knowledge Base manage for you?

- A) Docker images
- B) Ingestion, chunking, embedding, vector storage and retrieval
- C) IAM users
- D) Model training

### Q4. Why choose S3 Vectors for a small pilot Knowledge Base?

- A) It needs no embeddings
- B) It has a high hourly minimum
- C) It is the only option
- D) Low storage and query cost, no servers to manage

### Q5. `RetrieveAndGenerate` returns:

- A) Only vectors
- B) A guardrail
- C) A Docker image
- D) An answer with citations to the source documents

### Q6. Which Guardrails feature masks emails and phone numbers?

- A) Sensitive information filters
- B) Denied topics
- C) Word filters
- D) Grounding check

### Q7. A contextual grounding check flags:

- A) Answers not supported by the provided sources
- B) Wrong regions
- C) Long prompts
- D) Slow answers

### Q8. Can `ApplyGuardrail` check text from a non-Bedrock model?

- A) Only images
- B) Yes, it evaluates any text you send
- C) No
- D) Only Titan output

### Q9. A reason to keep custom retrieval instead of a Knowledge Base:

- A) It is always cheaper
- B) You need full control of chunking, ranking and permission logic
- C) Knowledge Bases cannot cite
- D) Custom code needs no tests

### Q10. Before choosing a Bedrock model, you must check:

- A) The model's age
- B) Quality on your tasks, latency, price and regional availability
- C) Nothing
- D) Only the logo

## Hands-on practical

### Guarded Bedrock RAG endpoint

Add `POST /chat/bedrock` to your copilot API: Knowledge Base retrieval (with a metadata filter for audience if you tagged documents), a Bedrock model via Converse, input and output guardrails, citations, and token/cost logging. Compare it with your custom endpoint on 20 golden questions.

**Steps:**

1. Use IAM role credentials, never access keys in code.
2. Log guardrail interventions.
3. Write a results table: accuracy, p95 latency, cost per 1,000.
4. Clean up anything you do not keep.

**Check:**

```bash
python eval_answers.py --endpoint /chat/bedrock
```

**Pass when:** The endpoint answers with citations, guardrails act on PII and legal questions, and the comparison table is committed.
