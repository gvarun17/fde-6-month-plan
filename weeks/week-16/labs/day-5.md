# Week 16 · Day 5 (Friday) — Incident drill and postmortem

**Goal:** Practise incident response on your own stack.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Ask a friend (or use a timer and a coin) to break one thing without telling you: wrong `DATABASE_URL`, stopped Ollama, deleted index, expired API key, full disk in a container.

2. Respond: detect (health checks/alarm), write the time, find impact, mitigate, fix, verify.

3. Post status updates every 10 minutes in a text file as if for the customer.

4. Write `docs/postmortems/2027-xx-xx-<title>.md`: summary, impact, timeline, root cause, what went well, what went wrong, action items (owner, date).

5. Add one action item to your runbook and one automated check that would have detected the problem sooner.

## Check that it works

```bash
ls docs/postmortems/ && grep -c 'Action items' docs/postmortems/*.md
```

**Expected result:** One postmortem file with an Action items section.

**Done when:** You restored service, wrote a blameless postmortem, and added one prevention.

[← Back to week 16](../README.md)
