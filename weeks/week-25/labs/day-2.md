# Week 25 · Day 2 (Tuesday) — GitHub portfolio polish

**Goal:** Make your 5 capstones recruiter-ready.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create a profile README (`<you>/<you>` repo) with a short intro and links to the 5 capstones.

2. Pin the 5 capstone repos. For each: add a CI badge, a demo GIF or video link, an architecture diagram and a 'Results' section.

3. Scan for secrets: `pip install detect-secrets && detect-secrets scan` in each repo (or use GitHub secret scanning). Remove and rotate anything found.

4. Delete or archive unfinished repos that distract.

## Check that it works

```bash
detect-secrets scan --all-files | python3 -c "import sys,json; print(sum(len(v) for v in json.load(sys.stdin)['results'].values()))"
```

**Expected result:** `0` findings in each repo (or only reviewed false positives).

**Done when:** 5 pinned repos with badges, demos and diagrams, and no secrets.

[← Back to week 25](../README.md)
