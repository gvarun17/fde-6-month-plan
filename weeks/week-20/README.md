# Week 20 — Serverless and AI on AWS (+ AWS AI Practitioner exam)

**Phase:** Phase 4 — Cloud and production delivery (weeks 19–23)  
**Dates:** Mon 12 Apr 2027 to Sun 18 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Many FDE deployments use managed services so that the customer does not run servers: Lambda for code,
API Gateway for HTTP, DynamoDB for data, and Amazon Bedrock for models. You also take your first certification this
week: AWS Certified AI Practitioner (AIF-C01), which proves you understand AI/ML and generative AI concepts on AWS.

## Learning objectives

At the end of this week, you can:

- Deploy a Python Lambda function and read its logs.
- Store and read data in DynamoDB with keys designed for the access pattern.
- Expose a Lambda through an API Gateway HTTP API.
- Call a foundation model on Amazon Bedrock with the Converse API (optional, paid).
- Explain the AIF-C01 domains and pass a practice exam.

## Study content

### Lambda

**AWS Lambda** runs your function when an event arrives (an HTTP call, a file in S3, a schedule). You pay per request and per
millisecond of run time; idle costs nothing. A function has a **handler** (`def handler(event, context)`), a **runtime** (Python 3.12+),
memory, a timeout (max 15 minutes) and an **execution role**. Logs go to **CloudWatch Logs**. A **cold start** is the first slower call.

### DynamoDB

**DynamoDB** is a managed NoSQL key-value database. Every item has a **partition key** (and an optional **sort key**). Design the keys
for your queries: for chat logs, `pk = conversation_id`, `sk = timestamp`. **On-demand** capacity charges per request. Reads by key are
fast; scans of the whole table are slow and costly.

### API Gateway

**API Gateway** gives your Lambda a public HTTPS URL. **HTTP APIs** are simpler and cheaper than REST APIs. It can add throttling,
CORS and authorizers (JWT). A **Lambda function URL** is an even simpler option for one function.

### Amazon Bedrock

**Amazon Bedrock** gives access to foundation models from several providers (for example Amazon Nova, Anthropic Claude, Meta Llama)
through one API. The **Converse API** uses the same message format for all models. Bedrock also offers **Knowledge Bases** (managed RAG),
**Guardrails** (content filters, PII redaction) and **Agents**. Pricing is per token; check the model's price and the regions where it is available.

### AIF-C01 exam map

The AWS Certified AI Practitioner exam has 5 domains: (1) fundamentals of AI and ML, (2) fundamentals of generative AI,
(3) applications of foundation models (RAG, prompt engineering, fine-tuning, evaluation), (4) guidelines for responsible AI,
(5) security, compliance and governance for AI solutions. You already practised much of (2), (3) and (5) in Phase 3.
Study the AWS service names: SageMaker, Bedrock, Comprehend, Textract, Rekognition, Transcribe, Lex, Kendra, Q.

## Diagrams

### Serverless feedback API

```mermaid
flowchart LR
  C["curl / UI"] -->|HTTPS POST /feedback| G["API Gateway (HTTP API)"]
  G --> L["Lambda: feedback_handler (Python)"]
  L -->|PutItem| D[("DynamoDB: copilot_feedback<br/>pk=conversation_id, sk=ts")]
  L --> W["CloudWatch Logs"]
```

### AIF-C01 domains

```mermaid
pie title AIF-C01 domain weights (from the exam guide)
  "Fundamentals of AI and ML" : 20
  "Fundamentals of generative AI" : 24
  "Applications of foundation models" : 28
  "Responsible AI" : 14
  "Security, compliance, governance" : 14
```

## Resources (free, official docs first)

- [AWS Lambda Developer Guide: Python](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)
- [Amazon DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)
- [API Gateway HTTP APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api.html)
- [Amazon Bedrock: Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html)
- [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/)
- [AIF-C01 exam guide](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html)
- [AWS Skill Builder: AIF-C01 exam prep plan (free)](https://skillbuilder.aws/category/exam-prep/ai-practitioner-AIF-C01)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Your first Lambda function | [labs/day-1.md](labs/day-1.md) |
| Tuesday | DynamoDB for copilot feedback | [labs/day-2.md](labs/day-2.md) |
| Wednesday | API Gateway HTTP API | [labs/day-3.md](labs/day-3.md) |
| Thursday | Amazon Bedrock with the Converse API (optional) | [labs/day-4.md](labs/day-4.md) |
| Friday | AIF-C01 practice and exam booking | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 20` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Certification:** take AIF-C01 on Sunday of this week. Log the result in `tracker/progress.md`.
- If you fail, the retake wait is short (check the current AWS retake policy). Review your weak domains and rebook within 2 weeks.
