# Week 18 · Day 1 (Monday) — Your first StateGraph (no LLM)

**Goal:** Learn nodes, edges, conditional routing and state without any model.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `~/fde/projects/agents-v2` with a venv. `pip install langgraph langgraph-checkpoint-sqlite`.

2. Copy `solutions/week-18-langgraph/graph_hitl.py` and read it. Delete the `ticket_agent` node and its edges for now.

3. Run it for "Where is order 42?" and "Can I return a chair?". Each question goes to a different node.

4. Print the graph structure: `print(app.get_graph().draw_mermaid())`. Paste the output into a Mermaid block in your notes.

5. Write 3 unit tests for `classify` and `route` (pure functions, no graph needed).

## Check that it works

```bash
python graph_hitl.py && pytest -q
```

**Expected result:** `Order 42 was Delivered on 2025-12-04 (Standard).`, then the returns answer, and the tests pass.

**Done when:** You can explain every node and edge, and the routing functions are tested.

[← Back to week 18](../README.md)
