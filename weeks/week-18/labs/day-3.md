# Week 18 · Day 3 (Wednesday) — Checkpoints and human approval

**Goal:** Pause the graph for approval and resume it from a saved checkpoint.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Put back the `ticket_agent` node from the reference file. Compile with `SqliteSaver(sqlite3.connect("checkpoints.db", check_same_thread=False))`.

2. Run "Open a ticket, order 42 is broken" with `thread_id="t3"`. Read `result["__interrupt__"]`.

3. Stop the Python process. Start a new process, load the same checkpointer, and run `app.invoke(Command(resume="approve"), {"configurable": {"thread_id": "t3"}})`.

4. Replace the fake ticket ID with a real call to your Orders API `POST /tickets` with an idempotency key (week 16).

5. Inspect history: `for s in app.get_state_history(config): print(s.next, s.values.get("answer"))`.

## Check that it works

```bash
python resume.py t3 approve
```

**Expected result:** In the second process: `Ticket <id> created for order 42.` The API shows exactly one ticket for that idempotency key.

**Done when:** Approval survives a process restart and creates exactly one ticket.

[← Back to week 18](../README.md)
