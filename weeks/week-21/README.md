# Week 21 — Cloud AI on AWS I: Bedrock models, Knowledge Bases and Guardrails

**Phase:** Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)  
**Dates:** Mon 19 Apr 2027 to Sun 25 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Many enterprise customers want AI that stays inside their AWS account, with managed services that their security
team already approves. Amazon Bedrock gives models, managed RAG (Knowledge Bases), safety filters (Guardrails) and evaluations.
An FDE must know when to use these managed parts and when to build custom ones. This week you rebuild parts of the copilot with
Bedrock services and compare cost, quality and control with your own code.

## Learning objectives

At the end of this week, you can:

- Choose a Bedrock model with evidence (quality, latency, price, region) and call it with Converse, including tool use.
- Create a Bedrock Knowledge Base on S3 with S3 Vectors as a low-cost vector store, and query it.
- Configure Bedrock Guardrails (PII, denied topics, grounding checks) and apply them to model calls.
- Compare managed RAG with your custom pgvector RAG on your eval set.
- Track and limit Bedrock cost, and clean up every resource.

## Study content

### Bedrock models and the Converse API

Bedrock offers models from several providers through one API. **Converse** uses one message format for all models and supports
**tool use** (`toolConfig`), system prompts and inference settings. Some models need **inference profiles** (cross-region IDs such as
`us.<model-id>`). Model availability and prices differ by region; check the model catalog before you design.

### Knowledge Bases

A **Bedrock Knowledge Base** is managed RAG: it reads documents from a data source (for example an S3 bucket), chunks them, embeds them
with a Bedrock embedding model, stores vectors in a vector store, and answers with `Retrieve` (chunks only) or `RetrieveAndGenerate`
(chunks + answer + citations). **Amazon S3 Vectors** can be the vector store; it is designed for low storage and query cost.

### Guardrails

**Bedrock Guardrails** apply policies to inputs and outputs: content filters, **denied topics** (for example legal advice), word filters,
**sensitive information filters** (block or mask PII such as emails and phone numbers), and **contextual grounding checks** (flag answers
not supported by the retrieved sources). You can attach a guardrail to a Converse call or call `ApplyGuardrail` on any text, also from non-Bedrock models.

### Managed vs custom

Managed services give speed, security reviews and less code. Custom code gives control over chunking, ranking, permissions and cost.
Many real deployments mix them: Bedrock models + Guardrails with custom retrieval, or Knowledge Bases with custom post-processing.
Decide with your eval numbers, the customer's security rules and the run cost.

### Cost control

Bedrock charges per input/output token (and per embedding token during ingestion). Knowledge Bases add vector-store costs (S3 Vectors:
storage + queries). Guardrails charge per text unit evaluated. Set budgets, tag resources, log tokens per request, and delete test resources.
Avoid vector stores with a fixed hourly minimum for small pilots.

## Diagrams

### Bedrock Knowledge Base with S3 Vectors

```mermaid
flowchart LR
  S3[("S3 bucket: kb/*.md")] -->|sync / ingestion job| KB["Bedrock Knowledge Base<br/>chunk + embed (Titan / other)"]
  KB --> SV[("S3 Vectors index")]
  Q["question"] --> R["RetrieveAndGenerate"]
  R --> SV
  R --> M["Bedrock model"]
  M --> G["Guardrail: PII mask, denied topics, grounding"]
  G --> A["answer + citations"]
```

### Where each Bedrock part fits in the copilot

```mermaid
flowchart TD
  U["user"] --> IN["ApplyGuardrail (input)"]
  IN --> AG["Agent (LangGraph)"]
  AG --> RET{"retrieval"}
  RET -->|option A| KB["Knowledge Base Retrieve"]
  RET -->|option B| PG["custom pgvector + rerank"]
  AG --> LLM["Converse + toolConfig"]
  LLM --> OUT["ApplyGuardrail (output, grounding)"]
```

## Resources (free, official docs first)

- [Amazon Bedrock: Converse API and tool use](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html)
- [Amazon Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html)
- [AWS blog: Cost-effective RAG with Knowledge Bases and S3 Vectors](https://aws.amazon.com/blogs/machine-learning/building-cost-effective-rag-applications-with-amazon-bedrock-knowledge-bases-and-amazon-s3-vectors)
- [Amazon S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html)
- [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)
- [Amazon Bedrock pricing](https://aws.amazon.com/bedrock/pricing/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Pick a Bedrock model with evidence | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Converse with tool use | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Knowledge Base on S3 with S3 Vectors | [labs/day-3.md](labs/day-3.md) |
| Thursday | Guardrails for PII, topics and grounding | [labs/day-4.md](labs/day-4.md) |
| Friday | Managed vs custom: a decision memo | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 21` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
