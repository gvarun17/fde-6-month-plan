# Week 24 · Day 3 (Wednesday) — Debug an unfamiliar codebase

**Goal:** Practise the debugging method on code you did not write.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Clone an open-source FastAPI project you have not seen, for example `git clone https://github.com/fastapi/full-stack-fastapi-template`.

2. Run it with its README (Docker Compose). Write down every problem you hit and how you solved it.

3. Trace one request end to end: pick an endpoint, find the route, the dependency functions, the database model and the test. Draw it as a Mermaid sequence diagram.

4. Break something on purpose in your copy (change a column name). Run the tests, read the failure, and find the cause using only search (`grep -rn`) and logs. Time yourself.

5. Write a 1-page 'onboarding notes' file for the next engineer.

## Check that it works

```bash
ls debug-notes/ && grep -c 'sequenceDiagram' debug-notes/*.md
```

**Expected result:** Notes with at least one sequence diagram of a real request path.

## Clean-up

- `docker compose down -v` in the cloned project.

**Done when:** You ran an unknown project, traced a request, and found an injected bug methodically.

[← Back to week 24](../README.md)
