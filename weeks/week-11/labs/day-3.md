# Week 11 · Day 3 (Wednesday) — PII masking

**Goal:** Apply Brightline's data rules to logs and answers.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Write `pii.py` with `mask_email("wei.brown1@example.com") -> "w***@example.com"` and `mask_text(text)` that masks every email and US phone number with regex.

2. Unit-test it with 6 cases (including text with two emails).

3. Apply `mask_text` to everything written to `traces.jsonl` and `agent_log.jsonl`.

4. Rule check in the agent: `customer_orders` may only return data for the customer ID of the signed-in user (pass it in, do not let the model choose it).

## Check that it works

```bash
pytest -q tests/test_pii.py && grep -c '@example.com' traces.jsonl
```

**Expected result:** Tests pass. The grep count shows only masked forms such as `w***@example.com` (no full addresses).

**Done when:** No full email address appears in any log file.

[← Back to week 11](../README.md)
