# Week 19 · Day 5 (Friday) — Incremental re-indexing

**Goal:** Re-index only what changed, safely.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Add `content_hash = sha256(text)` per document. On each run: skip unchanged docs; for changed docs delete old chunks then insert new ones in one transaction; delete chunks of removed docs.

2. Store `embed_model` with each chunk. If the configured model differs from the stored one, refuse to run incremental mode and print "full re-index needed".

3. Change one sentence in `warranty.md`, run the indexer, and check that only that document was re-embedded (log line).

4. Schedule the indexer with cron (nightly) and log a summary.

## Check that it works

```bash
python index_pg.py && python index_pg.py
```

**Expected result:** First run: N documents embedded. Second run: `0 changed, 8 skipped`.

**Done when:** Unchanged documents are skipped and an embedding-model change is detected.

[← Back to week 19](../README.md)
