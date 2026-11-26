# Week 06 · Day 5 (Friday) — Runbook and architecture docs · Demo and publish

**Goal:** Part A: Write the documents a customer team needs to run your service. Part B: Record a 5-minute customer demo and publish v2.0.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Runbook and architecture docs]** Create `docs/architecture.md` with the Mermaid diagram, the data flow and the security model (API key, HMAC, secrets in env).

2. Create `docs/runbook.md` with sections: Start/stop, Health checks, Logs, Re-run a failed load, Rotate API key, Rotate webhook secret, Known issues (the Same Day policy gap), Contacts.

3. Ask a friend (or pretend you are new) to follow the runbook from a fresh clone. Fix every unclear step.

4. Update README: problem, solution, quickstart, endpoints, screenshots, limits, next steps.

5. **[Part B — Demo and publish]** Write a demo script: 30 s problem, 2 min live run (load → quality report → API calls), 1 min security, 1 min limits and next steps, 30 s summary.

6. Rehearse twice with a timer.

7. Record with OBS Studio (free). Upload as an unlisted video and link it in the README.

8. Tag and push: `git tag v2.0 && git push --tags`. Add the project to your `fde-portfolio` table.

## Check that it works

```bash
# Part A
grep -c '^## ' docs/runbook.md
# Part B
git tag --list | grep v2.0 && grep -i 'demo' README.md
```

**Expected result:** Part A: At least `8` sections. Part B: `v2.0` and a line in the README with the demo link.

**Done when:** Part A: The runbook has 8+ sections and a fresh-clone test succeeds by following it. Part B: The repo is tagged v2.0 and the README links a demo of 5 minutes or less.

[← Back to week 06](../README.md)
