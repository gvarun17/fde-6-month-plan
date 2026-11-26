# Week 20 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: C

**Which service runs code on events without servers to manage?** → Lambda

Lambda is serverless compute.

### Q2 — Answer: B

**What is a Lambda cold start?** → The extra delay when a new execution environment starts

The first request to a new environment is slower.

### Q3 — Answer: A

**Good DynamoDB key design for chat logs:** → pk = conversation_id, sk = timestamp

Keys must match the main query pattern.

### Q4 — Answer: A

**Why avoid DynamoDB scans?** → They read the whole table: slow and costly

Query by key instead.

### Q5 — Answer: A

**What does API Gateway add in front of Lambda?** → An HTTPS endpoint, throttling and auth options

It manages the HTTP layer.

### Q6 — Answer: A

**Amazon Bedrock is:** → A managed service to use foundation models through one API

It also offers Knowledge Bases, Guardrails and Agents.

### Q7 — Answer: D

**Which AWS service extracts text and tables from scanned documents?** → Textract

Textract does OCR plus forms and tables.

### Q8 — Answer: D

**Which AIF-C01 domain covers bias and explainability?** → Guidelines for responsible AI

Responsible AI covers fairness, transparency and explainability.

### Q9 — Answer: B

**RAG vs fine-tuning: which updates knowledge without retraining?** → RAG

RAG retrieves current documents at query time.

### Q10 — Answer: D

**A Lambda role that only writes feedback should have:** → Only dynamodb:PutItem (and Query if needed) on that table

Least privilege.

## Practical — how to grade it

Pass when the endpoint works, the role allows only the needed DynamoDB actions on one table, invalid input gives 400, and clean-up is done or documented.
