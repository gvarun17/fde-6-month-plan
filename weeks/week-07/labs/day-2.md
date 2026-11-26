# Week 07 · Day 2 (Tuesday) — Call the model from Python

**Goal:** Use one client module for all providers and log usage.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create `~/fde/projects/ai-lab` with a venv. `pip install openai pydantic`.

2. Copy `../../solutions/week-13-llm/llm.py` from the course repo to `ai-lab/llm.py`. Read every line.

3. Run `python llm.py`. It prints an answer and `usage` + `latency_s`.

4. Change the temperature to 1.0 and run 3 times. Then 0.0 and run 3 times. Write what changed.

5. (Optional, free tier) Create a Gemini API key in Google AI Studio. `export LLM_PROVIDER=gemini GEMINI_API_KEY=...` and run again. Never commit the key.

## Check that it works

```bash
cd ~/fde/projects/ai-lab && python llm.py
```

**Expected result:** One sentence about FDEs, then a dict such as `{'usage': {'input': 30, 'output': 25}, 'latency_s': 1.8}` (numbers vary).

**Done when:** You can call the model from code and see token counts and latency.

[← Back to week 07](../README.md)
