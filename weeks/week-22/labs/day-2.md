# Week 22 · Day 2 (Tuesday) — Deploy to AgentCore Runtime

**Goal:** Run the agent in AWS with an execution role and logs.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on. Runtime bills per active session time (vCPU-hours and GB-hours). Do **not** use a VPC/NAT-gateway setup for this lab (a NAT gateway costs about $30+ per month even when idle).

## Steps

1. Install the AgentCore starter toolkit CLI (see the getting-started guide; the commands are usually `agentcore configure`, `agentcore launch`, `agentcore invoke`). Configure with your entry file and region.

2. Give the execution role only what it needs: invoke one Bedrock model, apply one guardrail, retrieve from one Knowledge Base, read one SSM path, write logs.

3. Launch. Invoke with 3 questions, including the ticket approval flow (interrupt → resume in a second call with the same session ID).

4. Open CloudWatch to find the logs and traces of the session.

## Check that it works

```bash
agentcore invoke '{"prompt": "Where is order 42?"}'
```

**Expected result:** A response with the order status, and log lines for that session in CloudWatch.

## Clean-up

- Destroy the runtime when you finish the week (toolkit `agentcore destroy`, or delete the runtime, its ECR repository and log group in the console).

**Done when:** The agent answers from AWS, approval works across two calls, and logs are visible.

[← Back to week 22](../README.md)
