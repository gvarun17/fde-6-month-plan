# Week 14 — Embeddings, vector search and RAG

**Phase:** Phase 3 — LLM and agent engineering (weeks 13–18)  
**Dates:** Mon 01 Mar 2027 to Sun 07 Mar 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

Customers want AI that answers from *their* documents, not from the internet. Retrieval-augmented
generation (RAG) does this: find the right passages, give them to the model, and make it cite them.
RAG is the most common first project in FDE deployments. This week you build a RAG pipeline over the
Brightline knowledge base.

## Learning objectives

At the end of this week, you can:

- Explain embeddings and cosine similarity.
- Split documents into chunks with metadata.
- Store and query vectors in Chroma.
- Build a RAG answer function that cites its sources.
- Make the model refuse when the documents do not contain the answer.

## Study content

### Embeddings

An **embedding** is a list of numbers (a vector) that represents the meaning of a text. Texts with similar meaning have vectors
that point in a similar direction. **Cosine similarity** measures this: 1 = same direction, 0 = unrelated. An **embedding model**
(for example `nomic-embed-text`) creates the vectors. Use the same embedding model for documents and questions.

### Chunking

Documents are too long to embed and send as one piece. **Chunking** splits them into passages (for example 50–300 words).
Too small: a chunk loses context. Too large: retrieval is less exact and prompts cost more. Split on natural boundaries
(headings, bullets, paragraphs) and keep **metadata**: source file, title, section. Metadata is how you cite sources.

### Vector databases

A **vector database** stores embeddings and finds the nearest ones to a query vector fast. **Chroma** runs locally in Python.
Others: **pgvector** (PostgreSQL extension), OpenSearch, Pinecone. All support "top-k" search and metadata filters
(for example `where={"doc": "warranty.md"}`).

### The RAG pipeline

**Indexing** (once): load → chunk → embed → store. **Answering** (each question): embed the question → retrieve top-k chunks →
build a prompt with the chunks and rules → generate → return the answer **with citations**. The system prompt must say:
answer only from the context, cite the source, and say "I don't know" when the context does not answer.

### When RAG fails

RAG fails in two places. **Retrieval failure:** the right chunk is not in the top-k (bad chunking, wrong words, k too small).
**Generation failure:** the chunk is there but the model ignores it or adds facts. You fix each one differently, so you must
measure each one separately (next week).

## Diagrams

### RAG: indexing and answering

```mermaid
flowchart TB
  subgraph Indexing["Indexing (once)"]
    D["kb/*.md"] --> C["chunk + metadata"] --> E1["embed (nomic-embed-text)"] --> V[("Chroma")]
  end
  subgraph Answering["Answering (each question)"]
    Q["question"] --> E2["embed"] --> R["top-k search"] --> V
    V --> K["k chunks + sources"] --> P["prompt: rules + chunks + question"] --> L["LLM"] --> A["answer + citations"]
  end
```

### Cosine similarity idea

```mermaid
flowchart LR
  Q["'return a chair'"] -->|0.82| A["returns-policy chunk: furniture 14 days"]
  Q -->|0.41| B["shipping-policy chunk"]
  Q -->|0.12| C["account-security chunk"]
```

## Resources (free, official docs first)

- [Ollama: Embeddings](https://docs.ollama.com/capabilities/embeddings)
- [Chroma documentation](https://docs.trychroma.com/)
- [pgvector (PostgreSQL extension)](https://github.com/pgvector/pgvector)
- [Anthropic: Contextual retrieval (chunking ideas)](https://www.anthropic.com/news/contextual-retrieval)
- [Lewis et al. 2020: RAG paper](https://arxiv.org/abs/2005.11401)
- [Course chunker (reference)](../../solutions/week-15-rag-eval/retrieval.py)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Embeddings and cosine similarity by hand | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Chunk the knowledge base | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Index in Chroma and search | [labs/day-3.md](labs/day-3.md) |
| Thursday | RAG answers with citations | [labs/day-4.md](labs/day-4.md) |
| Friday | Refuse when the answer is not in the documents | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 14` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
