# Week 20 · Day 4 (Thursday) — Amazon Bedrock with the Converse API (optional)

**Goal:** Call a hosted model through the same `llm.py` client.

> 💲 **Cost warning:** Paid: Bedrock charges per token. This lab uses a small model and about 20 short calls — usually well under $0.10. Check the model price on the Bedrock pricing page first. Your account may need the Paid plan for Bedrock; credits still apply.

## Steps

1. Console → Amazon Bedrock → Model catalog. Pick a small, low-cost text model available in your region (for example Amazon Nova Micro). If the console asks you to request access or accept terms, do it for that model only.

2. `pip install boto3`. Set `export LLM_PROVIDER=bedrock AWS_REGION=us-east-1 LLM_MODEL=<model id from the catalog>`.

3. Run `python llm.py` from your ai-lab. Then run your week 13 extraction tests on Bedrock.

4. Compare quality, latency and tokens with your local model. Add a row to `model_choice.md`.

5. (Reading only) Read about Bedrock Guardrails and Knowledge Bases. Write 3 lines on when you would use each instead of your own code.

## Check that it works

```bash
LLM_PROVIDER=bedrock python llm.py
```

**Expected result:** One sentence about FDEs and a usage dict with input/output token counts.

## Clean-up

- No resources stay running. Check Billing → Bills after 24 h to see the real cost.

**Done when:** You called Bedrock through your provider switch and recorded the cost.

[← Back to week 20](../README.md)
