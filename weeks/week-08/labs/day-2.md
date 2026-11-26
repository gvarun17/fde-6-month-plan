# Week 08 · Day 2 (Tuesday) — Chunk the knowledge base

**Goal:** Create good chunks with metadata.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Read `solutions/week-15-rag-eval/retrieval.py`, function `chunk_markdown`.

2. Write your own `chunker.py`: split each `data/kb/*.md` (skip README.md) on bullets/table rows/paragraphs, max 60 words, and prefix each chunk with the document title.

3. Each chunk is a dict: `id` (e.g. `returns-policy.md#2`), `doc`, `title`, `text`.

4. Print the number of chunks and the 3 longest chunks. Check that no chunk cuts a sentence in half.

## Check that it works

```bash
python chunker.py | head -3
```

**Expected result:** About 15–25 chunks (the reference chunker makes 18), each with a doc name and a title prefix.

**Done when:** All chunks have metadata and readable text.

[← Back to week 08](../README.md)
