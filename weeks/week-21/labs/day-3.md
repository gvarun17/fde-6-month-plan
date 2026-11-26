# Week 21 · Day 3 (Wednesday) — Knowledge Base on S3 with S3 Vectors

**Goal:** Create managed RAG over the Brightline KB at low cost.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. Ingestion embeds about 20 chunks (fractions of a cent). S3 Vectors storage and queries for this size cost cents. Choose **S3 Vectors** (or Quick create with S3 Vectors) as the vector store, not a store with an hourly minimum.

## Steps

1. Use your KB bucket from week 13 (`s3://$BUCKET/kb/`).

2. Bedrock console → Knowledge Bases → Create (with vector store). Data source: your S3 prefix. Embedding model: a Bedrock text embedding model. Vector store: **Amazon S3 Vectors** (quick create).

3. Start the sync (ingestion job). Wait until it shows all documents.

4. Test in the console, then from Python: `boto3.client("bedrock-agent-runtime").retrieve_and_generate(input={"text": q}, retrieveAndGenerateConfiguration={"type": "KNOWLEDGE_BASE", "knowledgeBaseConfiguration": {"knowledgeBaseId": KB_ID, "modelArn": MODEL_ARN}})`.

5. Print the answer and `citations[].retrievedReferences[].location`.

## Check that it works

```bash
python kb_ask.py "Who must approve a 30% discount?"
```

**Expected result:** An answer that says a sales manager, with a citation pointing to `s3://.../kb/discounts-and-pricing.md`.

## Clean-up

- Keep the Knowledge Base for labs 4–5 and Capstone 5, or delete it now: delete the Knowledge Base, then the S3 vector bucket/index it created, then check the S3 Vectors console is empty.

**Done when:** Managed RAG answers with S3 citations.

[← Back to week 21](../README.md)
