# Week 20 exam — Serverless and AI on AWS (+ AWS AI Practitioner exam)

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 20`

## Multiple-choice questions

### Q1. Which service runs code on events without servers to manage?

- A) S3
- B) RDS
- C) Lambda
- D) EC2

### Q2. What is a Lambda cold start?

- A) A billing alert
- B) The extra delay when a new execution environment starts
- C) A timeout
- D) A failed deploy

### Q3. Good DynamoDB key design for chat logs:

- A) pk = conversation_id, sk = timestamp
- B) pk = rating
- C) Only a scan
- D) pk = random number

### Q4. Why avoid DynamoDB scans?

- A) They read the whole table: slow and costly
- B) They delete data
- C) They are not allowed
- D) They are free

### Q5. What does API Gateway add in front of Lambda?

- A) An HTTPS endpoint, throttling and auth options
- B) GPU access
- C) A database
- D) Model training

### Q6. Amazon Bedrock is:

- A) A managed service to use foundation models through one API
- B) A CI tool
- C) A data warehouse
- D) A VPN

### Q7. Which AWS service extracts text and tables from scanned documents?

- A) Rekognition
- B) Polly
- C) Lex
- D) Textract

### Q8. Which AIF-C01 domain covers bias and explainability?

- A) Fundamentals of AI and ML
- B) Applications of FMs only
- C) Security only
- D) Guidelines for responsible AI

### Q9. RAG vs fine-tuning: which updates knowledge without retraining?

- A) Fine-tuning
- B) RAG
- C) Neither
- D) Both need retraining

### Q10. A Lambda role that only writes feedback should have:

- A) dynamodb:*
- B) AdministratorAccess
- C) No role
- D) Only dynamodb:PutItem (and Query if needed) on that table

## Hands-on practical

### Serverless feedback endpoint, end to end

Rebuild the feedback API from scratch in under 60 minutes with your notes only: table, function, least-privilege role, HTTP API, throttling. Then write a 5-line runbook entry and clean everything up.

**Steps:**

1. Time yourself.
2. Test valid and invalid requests.
3. Read the logs for one request.
4. Delete the API, function and table (unless you keep them for Capstone 4).

**Check:**

```bash
curl -s -X POST $URL -d '{"conversation_id":"exam","rating":1}' && aws dynamodb query --table-name copilot_feedback --key-condition-expression 'pk = :c' --expression-attribute-values '{":c":{"S":"exam"}}' --query Count
```

**Pass when:** It works in under 60 minutes, invalid input returns 400, and you cleaned up (or noted what you kept).
