# Week 09 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: A

**What is hit rate@3?** → The share of questions where the right doc is in the top 3 results

It measures retrieval recall at k.

### Q2 — Answer: B

**If the right result is always at rank 2, MRR is:** → 0.5

MRR averages 1/rank: 1/2 = 0.5.

### Q3 — Answer: A

**Why keep the golden set fixed while you tune?** → So results are comparable between experiments

Changing the test set hides the effect of your changes.

### Q4 — Answer: B

**BM25 is strongest at:** → Exact words, IDs and numbers

Keyword search matches exact terms.

### Q5 — Answer: C

**What does RRF do?** → Merges ranked lists by summing 1/(k + rank)

Items high in several lists rise to the top.

### Q6 — Answer: C

**Retrieval metrics are low. What should you fix first?** → Chunking, search type or k

The model cannot use text it never receives.

### Q7 — Answer: A

**A weakness of LLM-as-judge is:** → It can be biased or wrong, so you check samples by hand

Treat the judge as a tool, not as the truth.

### Q8 — Answer: C

**Good experiment practice:** → Change one thing, run the full eval, record results

One change at a time shows cause and effect.

### Q9 — Answer: D

**Faithfulness measures:** → Whether the answer is supported by the given context

Unfaithful answers add facts not in the sources.

### Q10 — Answer: A

**Which belongs in a quality report for a customer?** → Target, method, results table, chosen setup, known gaps

Decision makers need numbers and limits.

## Practical — how to grade it

Pass when the thresholds are enforced by exit code and the summary prints both metrics. This is the base of the CI quality gate in week 15.
