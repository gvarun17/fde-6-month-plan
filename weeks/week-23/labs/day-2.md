# Week 23 · Day 2 (Tuesday) — Precomputed index in S3

**Goal:** Build embeddings once and load them in the cloud.

> 💲 **Cost warning:** Embedding 20 chunks with a hosted model costs a fraction of a cent (Bedrock) or is free (Gemini free tier).

## Steps

1. Write `scripts/build_index.py`: chunk the KB, embed with the **same provider you will use in the cloud** (Bedrock Titan embeddings or Gemini), and write `index.json` with `id, doc, text, vector` per chunk plus the model name.

2. Upload: `aws s3 cp index.json s3://$BUCKET/index/index.json`.

3. In `copilot/retrieval.py`, add `CloudIndex`: at cold start, download from S3, store vectors in a numpy array, and search with cosine similarity. Check that the query embedding model equals the index model.

4. Run your retrieval eval with `CloudIndex` locally. Same thresholds as before.

## Check that it works

```bash
python -m evals --retrieval-only --index s3
```

**Expected result:** hit rate@3 ≥ 0.9 with the cloud index.

**Done when:** The cloud index passes the retrieval gate.

[← Back to week 23](../README.md)
