# Week 12 · Day 2 (Tuesday) — Streamlit chat UI

**Goal:** Build a demo UI that shows sources and steps.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. `pip install streamlit`. Create `ui/app.py` with `st.chat_input`, a chat history in `st.session_state`, and calls to your API.

2. Show sources under each answer and the tool steps in `st.expander("How I answered")`.

3. Show the approval flow: a pending action shows two buttons (Approve / Cancel).

4. Add thumbs up/down that write feedback to `feedback.jsonl`.

## Check that it works

```bash
streamlit run ui/app.py
```

**Expected result:** A browser page with the chat. A question shows the answer, sources and steps; approvals use buttons.

**Done when:** A non-technical person can use the UI without help.

[← Back to week 12](../README.md)
