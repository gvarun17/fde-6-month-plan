# Week 13 · Day 4 (Thursday) — Structured extraction with validation

**Goal:** Turn customer emails into validated JSON for routing.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. Create `extract.py` with a Pydantic model:
   ```python
   from typing import Literal
   from pydantic import BaseModel, Field

   class Ticket(BaseModel):
       order_id: int | None = Field(default=None, description="order number if present")
       intent: Literal["return", "shipping_status", "warranty", "billing", "other"]
       priority: Literal["P1", "P2", "P3"]
       summary: str = Field(max_length=120)
   ```

2. Prompt: give the JSON schema (`Ticket.model_json_schema()`), the priority rules from `support-hours-and-escalation.md`, and ask for JSON only. Call `chat(..., json_mode=True)`.

3. Validate: `Ticket.model_validate_json(text)`. On `ValidationError`, retry once with the error text added to the prompt.

4. Test with 5 emails, for example: "Order 42 arrived broken, I need a refund" and "Our whole company cannot place orders since 9am!!".

## Check that it works

```bash
python extract.py "Our whole company cannot place orders since 9am!!"
```

**Expected result:** Valid JSON such as `{"order_id": null, "intent": "other", "priority": "P1", ...}`. Order 42 broken → intent `return`, order_id 42.

**Done when:** At least 4 of 5 test emails give valid JSON with the right priority.

[← Back to week 13](../README.md)
