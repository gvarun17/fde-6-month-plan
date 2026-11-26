# Week 15 — RAG quality and evaluation

**Phase:** Phase 3 — LLM and agent engineering (weeks 13–18)  
**Dates:** Mon 08 Mar 2027 to Sun 14 Mar 2027  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

A demo that works on 3 questions is not a deployment. Customers ask: "How do you know it is right?"
FDEs answer with evaluations: a test set, metrics for retrieval and answers, and a report that shows the
effect of each change. This week you build an evaluation harness and use it to improve your RAG system.

## Learning objectives

At the end of this week, you can:

- Build a golden test set and explain why it must stay fixed.
- Measure retrieval with hit rate@k and MRR.
- Measure answers with rule checks and an LLM-as-judge.
- Compare keyword (BM25), vector and hybrid search with reciprocal rank fusion.
- Run experiments (chunk size, k, prompt) and report results in a table.

## Study content

### Golden test sets

A **golden set** is a fixed list of questions with known correct answers and sources. The course gives 20 in
`data/kb_eval.jsonl`. In real work, build it with the customer: real user questions, expected answers, and edge cases.
Keep it **fixed** while you tune, so you compare like with like. Add new cases when users find bugs.

### Retrieval metrics

**Hit rate@k:** the share of questions where the right document is in the top k results. **MRR** (mean reciprocal rank):
the average of 1/rank of the first right result (1.0 if always first, 0.5 if always second). Measure retrieval **before**
the LLM. If retrieval is bad, prompt changes cannot fix it.

### Answer metrics

Simple **rule checks** are cheap and exact: does the answer contain "14"? does it cite the right file? For open answers,
use an **LLM-as-judge**: a second prompt scores the answer for correctness and faithfulness to the context (1–5) with a short reason.
Judges are imperfect: check a sample by hand, and keep the judge prompt fixed.

### Hybrid search

**BM25** (keyword search) is great for exact words, IDs and numbers. **Vector search** is great for meaning and paraphrases.
**Hybrid search** runs both and merges the lists. **Reciprocal rank fusion (RRF):** score = Σ 1/(60 + rank) over the lists.
A **reranker** model can re-order the top results for even better precision.

### Experiment discipline

Change **one thing** at a time: chunk size, k, embedding model, prompt, or search type. Run the full eval each time.
Record results in a table with the date and the git commit. Watch **latency and cost** as well as quality.
Ship the simplest setup that meets the customer's target.

## Diagrams

### Evaluation harness

```mermaid
flowchart LR
  G["kb_eval.jsonl (fixed)"] --> R["retriever(q, k)"]
  R --> M1["hit_rate@k, MRR"]
  R --> A["rag.answer(q)"]
  A --> M2["rule checks: contains + citation"]
  A --> J["LLM-as-judge 1–5"]
  M1 --> T["results table (commit, config, metrics, latency)"]
  M2 --> T
  J --> T
```

### Hybrid search with RRF

```mermaid
flowchart LR
  Q["question"] --> B["BM25 ranks"]
  Q --> V["vector ranks"]
  B --> F["RRF: Σ 1/(60 + rank)"]
  V --> F
  F --> K["merged top-k"]
```

## Resources (free, official docs first)

- [Reference: retrieval + eval script](../../solutions/week-15-rag-eval/retrieval.py)
- [rank-bm25 (Python BM25)](https://github.com/dorianbrown/rank_bm25)
- [Cormack et al.: Reciprocal Rank Fusion](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)
- [Anthropic: Create strong empirical evaluations](https://docs.claude.com/en/docs/test-and-evaluate/develop-tests)
- [OpenAI cookbook: evaluation examples](https://cookbook.openai.com/)
- [Ragas documentation (RAG metrics library)](https://docs.ragas.io/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Retrieval metrics: BM25 baseline | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Vector retrieval metrics | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Hybrid search with RRF | [labs/day-3.md](labs/day-3.md) |
| Thursday | Answer evaluation: rules + LLM judge | [labs/day-4.md](labs/day-4.md) |
| Friday | Run experiments and write a quality report | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 15` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
