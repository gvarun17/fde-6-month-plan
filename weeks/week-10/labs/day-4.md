# Week 10 · Day 4 (Thursday) — Human approval for actions

**Goal:** Add a tool that changes data, behind an approval step.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Add `create_ticket(order_id, priority, summary)`. Do **not** run it directly. When the model calls it, the agent returns a `pending_action` to the user: "Create P2 ticket for order 42: 'Damaged on arrival'? (y/n)".

2. Only on `y` call your Orders API `POST /tickets` (week 5) with the API key. Log the approver and time.

3. Add handover rules from `support-hours-and-escalation.md`: if the user asks for a human, or the topic is legal, stop and return `handover: true` with a summary for the human agent.

4. Test both paths.

## Check that it works

```bash
printf 'y\n' | python agent.py "Please open a ticket: order 42 arrived broken"
```

**Expected result:** A confirmation question, then `201` from the API and the ticket ID. "I want to talk to a person" returns `handover: true`.

**Done when:** No data-changing tool runs without approval, and handover works.

[← Back to week 10](../README.md)
