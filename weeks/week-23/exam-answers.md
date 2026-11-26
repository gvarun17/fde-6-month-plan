# Week 23 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**Why keep stable interfaces between agent parts?** → To swap managed and custom parts without rewriting the system

Interfaces isolate change.

### Q2 — Answer: A

**If Terraform does not support an AgentCore resource yet, you should:** → Script it with the SDK/CLI and keep the script in Git

Every step must be reproducible.

### Q3 — Answer: B

**Which eval suites must block a release?** → Permission leaks, attacks and memory isolation

Security failures are must-pass.

### Q4 — Answer: C

**Why run evals against the deployed cloud system?** → Config, permissions and services can differ from local

Test what users will use.

### Q5 — Answer: D

**The biggest cost driver of most LLM agents is usually:** → Model tokens

Measure it per chat.

### Q6 — Answer: A

**An ADR for the agent platform should compare:** → Options such as AgentCore, Lambda and ECS with consequences

Record context, options, decision and consequences.

### Q7 — Answer: B

**An executive summary should include:** → Problem, results, risks/controls, cost and next step

One page for decision makers.

### Q8 — Answer: A

**Teardown is complete when:** → The tagging API and console checks show no project resources

Verify, do not assume.

### Q9 — Answer: C

**A multi-agent answer covers order status and return policy. Which hops are expected?** → order_agent and policy_agent

Mixed questions need two specialists.

### Q10 — Answer: B

**Why add memory-isolation tests?** → To prove one user's stored data never reaches another user

Isolation is a privacy requirement.

## Practical — how to grade it

All must-haves in the Capstone 5 brief must pass, including permissions 5/5, MCP attacks 2/2, memory isolation 3/3, and approval resume across calls.
