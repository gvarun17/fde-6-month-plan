# Week 19 — Advanced RAG: pgvector, reranking, document parsing and permissions

**Phase:** Phase 4 — Advanced AI, agents and cloud AI (weeks 18–23)  
**Dates:** Mon 05 Apr 2027 to Sun 11 Apr 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Real customer knowledge is not 8 clean Markdown files. It is thousands of PDFs, wiki pages and tickets, with
different access rights per team. Your RAG must scale, read messy documents, rank well, and never show a user a document
they are not allowed to see. This week you move retrieval into PostgreSQL with pgvector, add reranking and query rewriting,
parse PDFs, and enforce permissions in retrieval.

## Learning objectives

At the end of this week, you can:

- Store and search embeddings in PostgreSQL with pgvector, with metadata filters.
- Parse PDFs into clean, structured chunks with source and page metadata.
- Improve ranking with a cross-encoder reranker and query rewriting.
- Enforce document-level permissions inside retrieval, not in the prompt.
- Re-index only changed documents using content hashes.

## Study content

### pgvector

**pgvector** adds a `vector(n)` column type and distance operators to PostgreSQL: `<->` (L2), `<=>` (cosine distance), `<#>` (inner product).
You can store chunks, metadata and vectors in one table, join them with business data, and filter with normal SQL
(`WHERE audience = ANY(%s)`). Indexes (HNSW or IVFFlat) make search fast for large tables. Many customers already run PostgreSQL,
so pgvector avoids a new database.

### Parsing documents

PDFs store text by position, not by meaning. Parsing tools (for example `pypdf` for simple text, or layout-aware tools for tables)
extract text page by page. Clean it: remove headers/footers, fix broken lines, keep headings. Store `source`, `page` and `section`
with each chunk so citations point to a page. Scanned PDFs need OCR (for example Amazon Textract).

### Reranking and query rewriting

Vector search is fast but rough. A **reranker** (a cross-encoder model) reads the question and each candidate chunk together
and scores relevance more precisely. Pattern: retrieve top 20 → rerank → keep top 3. **Query rewriting** turns a vague or long question
into one or more focused search queries (multi-query), or expands abbreviations. Measure both with your eval set: they add latency.

### Permission-aware retrieval

Each chunk carries access metadata (for example `audience: public | support | finance`). Retrieval filters by the **user's roles,
taken from the verified token**, before ranking. Never retrieve everything and ask the model to "ignore restricted parts": the model
already saw the text. Test it: a public user must never get an internal chunk, even with a clever question.

### Incremental indexing

Re-embedding everything on each change is slow and costly. Store a **content hash** per document. On each run, embed only new or changed
documents, delete chunks of removed documents, and keep a log. Record the embedding model name; a model change means a full re-index.

## Diagrams

### Advanced retrieval pipeline

```mermaid
flowchart LR
  Q["question + user roles (from JWT)"] --> RW["query rewrite (1–3 queries)"]
  RW --> V["pgvector search, top 20<br/>WHERE audience = ANY(roles)"]
  RW --> B["BM25 search, top 20 (same filter)"]
  V --> F["RRF fusion"]
  B --> F
  F --> RR["cross-encoder rerank"] --> K["top 3 chunks + page citations"]
```

### Incremental indexing

```mermaid
flowchart TD
  D["documents (md, pdf)"] --> H["sha256 of content"]
  H --> C{"hash changed?"}
  C -- no --> S["skip"]
  C -- yes --> P["parse → chunk → embed"] --> U["upsert chunks (doc_id, page, audience, vector)"]
  X["document removed"] --> DEL["delete its chunks"]
```

## Resources (free, official docs first)

- [pgvector (GitHub README)](https://github.com/pgvector/pgvector)
- [pgvector-python](https://github.com/pgvector/pgvector-python)
- [pypdf documentation](https://pypdf.readthedocs.io/)
- [Sentence Transformers: Cross-encoders](https://sbert.net/docs/cross_encoder/usage/usage.html)
- [Anthropic: Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [Amazon Textract (OCR for scanned documents)](https://docs.aws.amazon.com/textract/latest/dg/what-is.html)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | pgvector in Docker | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Parse a PDF into cited chunks | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Reranking and query rewriting | [labs/day-3.md](labs/day-3.md) |
| Thursday | Permission-aware retrieval | [labs/day-4.md](labs/day-4.md) |
| Friday | Incremental re-indexing | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 19` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
