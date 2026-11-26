# Week 16 · Day 3 (Wednesday) — Reliability: idempotency key and circuit breaker

**Goal:** Make ticket creation safe to retry and protect a failing dependency.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. In `POST /tickets` (Orders API) accept a header `Idempotency-Key`. Store key → response for 24 h. A repeated key returns the stored response with the same ticket ID.

2. Write a test that sends the same request 3 times with one key and asserts 1 ticket exists.

3. In the copilot, wrap calls to the Orders API in a small circuit breaker: after 3 failures in 30 s, open for 60 s and return a fallback ("Order lookup is unavailable, a human agent will help").

4. Stop the Orders API and check that the copilot answers quickly with the fallback instead of hanging.

## Check that it works

```bash
pytest -q tests/test_idempotency.py tests/test_breaker.py
```

**Expected result:** Tests pass: one ticket for three identical requests; the breaker opens after 3 failures.

**Done when:** Retries cannot create duplicates and a dead dependency does not freeze the copilot.

[← Back to week 16](../README.md)
