# Week 12 · Day 4 (Thursday) — Runbook and architecture docs

**Goal:** Write the documents a customer team needs to run your service.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `docs/architecture.md` with the Mermaid diagram, the data flow and the security model (API key, HMAC, secrets in env).

2. Create `docs/runbook.md` with sections: Start/stop, Health checks, Logs, Re-run a failed load, Rotate API key, Rotate webhook secret, Known issues (the Same Day policy gap), Contacts.

3. Ask a friend (or pretend you are new) to follow the runbook from a fresh clone. Fix every unclear step.

4. Update README: problem, solution, quickstart, endpoints, screenshots, limits, next steps.

## Check that it works

```bash
grep -c '^## ' docs/runbook.md
```

**Expected result:** At least `8` sections.

**Done when:** The runbook has 8+ sections and a fresh-clone test succeeds by following it.

[← Back to week 12](../README.md)
