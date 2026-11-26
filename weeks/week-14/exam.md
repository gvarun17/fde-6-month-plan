# Week 14 exam — Serverless and AI on AWS (+ AWS AI Practitioner exam)

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 14`

## Multiple-choice questions

### Q1. Which service runs code on events without servers to manage?

- A) Lambda
- B) S3
- C) EC2
- D) RDS

### Q2. What is a Lambda cold start?

- A) The extra delay when a new execution environment starts
- B) A billing alert
- C) A timeout
- D) A failed deploy

### Q3. Good DynamoDB key design for chat logs:

- A) pk = rating
- B) pk = random number
- C) pk = conversation_id, sk = timestamp
- D) Only a scan

### Q4. Why avoid DynamoDB scans?

- A) They read the whole table: slow and costly
- B) They are not allowed
- C) They delete data
- D) They are free

### Q5. What does API Gateway add in front of Lambda?

- A) An HTTPS endpoint, throttling and auth options
- B) GPU access
- C) A database
- D) Model training

### Q6. Amazon Bedrock is:

- A) A data warehouse
- B) A VPN
- C) A CI tool
- D) A managed service to use foundation models through one API

### Q7. Which AWS service extracts text and tables from scanned documents?

- A) Rekognition
- B) Textract
- C) Lex
- D) Polly

### Q8. Which AIF-C01 domain covers bias and explainability?

- A) Security only
- B) Fundamentals of AI and ML
- C) Guidelines for responsible AI
- D) Applications of FMs only

### Q9. RAG vs fine-tuning: which updates knowledge without retraining?

- A) Fine-tuning
- B) RAG
- C) Neither
- D) Both need retraining

### Q10. A Lambda role that only writes feedback should have:

- A) dynamodb:*
- B) No role
- C) Only dynamodb:PutItem (and Query if needed) on that table
- D) AdministratorAccess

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
