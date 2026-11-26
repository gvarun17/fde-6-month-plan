# Week 24 · Day 2 (Tuesday) — Scoping document

**Goal:** Turn the problem statement into a scope the customer can sign.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Write `discovery/scope.md`: goals, non-goals, users, requirements (MoSCoW), acceptance criteria (Given/When/Then), dependencies, risks with mitigation, milestones (2-week pilot plan), RACI table (who is Responsible, Accountable, Consulted, Informed).

2. Add 3 acceptance criteria that you can test automatically with your eval suite.

3. Write a change-request template.

4. Review: could a different engineer build this from the doc? Fix any vague requirement.

## Check that it works

```bash
grep -c 'Given' discovery/scope.md
```

**Expected result:** At least `5` acceptance criteria in Given/When/Then form.

**Done when:** The scope has clear non-goals, testable criteria, and a RACI table.

[← Back to week 24](../README.md)
