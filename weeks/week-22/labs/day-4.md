# Week 22 · Day 4 (Thursday) — Agent memory with privacy rules

**Goal:** Add short- and long-term memory without leaking data between users.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. Memory charges per stored event and retrieval (cents at lab volume).

## Steps

1. Create an AgentCore Memory resource with short-term events and one long-term strategy (for example user preferences or session summaries).

2. In the agent: write each turn as an event with `actor_id = user ID from the JWT` and `session_id`; before answering, read the recent turns and relevant long-term records for that actor only.

3. Mask emails and phones before writing memory (reuse your PII masker).

4. Test isolation: user A states a preference; user B must never see it. Test deletion: delete user A's records and confirm they are gone.

5. Write the memory policy in `docs/memory-policy.md`: what is stored, retention, deletion, who can read it.

## Check that it works

```bash
pytest -q tests/test_memory_isolation.py
```

**Expected result:** Tests pass: memories are per user, masked, and deletable.

## Clean-up

- Delete the memory resource when you no longer need it.

**Done when:** Memory improves a follow-up question for the same user and never crosses users.

[← Back to week 22](../README.md)
