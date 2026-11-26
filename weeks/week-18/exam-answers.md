# Week 18 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**In LangGraph, what is a node?** → A step (function) that reads state and returns an update

Nodes are functions; edges connect them.

### Q2 — Answer: C

**What does a conditional edge do?** → Chooses the next node based on the state

A routing function returns the next node name.

### Q3 — Answer: B

**Why use the `add_messages` reducer?** → To append new messages to the list instead of overwriting

Reducers define how updates merge.

### Q4 — Answer: C

**What does `interrupt()` require?** → A checkpointer

State must be saved to resume later.

### Q5 — Answer: A

**How do you resume an interrupted graph?** → `invoke(Command(resume=value), config)` with the same thread_id

The thread ID finds the saved state.

### Q6 — Answer: B

**Which checkpointer fits production better?** → A database-backed saver (SQLite/Postgres)

In-memory state is lost when the process stops.

### Q7 — Answer: D

**What is a supervisor in a multi-agent system?** → A router that decides which specialist acts next

The supervisor coordinates specialists.

### Q8 — Answer: A

**When should you add more agents?** → Only when one well-tooled agent fails your evals

More agents add cost, latency and failure points.

### Q9 — Answer: A

**`recursion_limit` protects against:** → Endless tool/model loops

It caps the number of steps.

### Q10 — Answer: A

**What is an ADR?** → An architecture decision record: context, options, decision, consequences

ADRs explain why a design was chosen.

## Practical — how to grade it

Check: the refund tool is only reachable through the approval node; the test for a never-paused thread handles the error cleanly; the approver is recorded in state. Full marks when all 4 tests pass.
