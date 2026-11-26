# Week 25 · Day 5 (Friday) — AI-assisted coding round

**Goal:** Show that you can use an AI assistant well, not blindly.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Pick a small feature for your copilot (for example "export a conversation as Markdown").

2. Use an AI coding assistant. Before you accept code, write down: what you asked, what it produced, what you checked (tests, reading), what you changed.

3. Make it write tests first. Then run them. Find at least one mistake in the AI's code and fix it.

4. Prepare a 3-minute explanation: how you split the task, how you verified, what you would not trust an assistant with (security, data access rules).

## Check that it works

```bash
pytest -q && cat ai-assist-notes.md
```

**Expected result:** Passing tests and notes that show at least one AI mistake you caught.

**Done when:** You can explain your verification process in 3 minutes.

[← Back to week 25](../README.md)
