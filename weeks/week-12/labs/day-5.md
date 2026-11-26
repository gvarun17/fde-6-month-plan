# Week 12 · Day 5 (Friday) — Demo and publish

**Goal:** Record a 5-minute customer demo and publish v2.0.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Write a demo script: 30 s problem, 2 min live run (load → quality report → API calls), 1 min security, 1 min limits and next steps, 30 s summary.

2. Rehearse twice with a timer.

3. Record with OBS Studio (free). Upload as an unlisted video and link it in the README.

4. Tag and push: `git tag v2.0 && git push --tags`. Add the project to your `fde-portfolio` table.

## Check that it works

```bash
git tag --list | grep v2.0 && grep -i 'demo' README.md
```

**Expected result:** `v2.0` and a line in the README with the demo link.

**Done when:** The repo is tagged v2.0 and the README links a demo of 5 minutes or less.

[← Back to week 12](../README.md)
