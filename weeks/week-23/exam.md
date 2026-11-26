# Week 23 exam — Capstone 5: Multi-agent Operations Copilot on AWS

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 23`

## Multiple-choice questions

### Q1. Why keep stable interfaces between agent parts?

- A) To slow changes
- B) To swap managed and custom parts without rewriting the system
- C) To use more code
- D) Required by AWS

### Q2. If Terraform does not support an AgentCore resource yet, you should:

- A) Script it with the SDK/CLI and keep the script in Git
- B) Use root keys
- C) Skip the resource
- D) Click in the console and forget

### Q3. Which eval suites must block a release?

- A) Only cost
- B) Permission leaks, attacks and memory isolation
- C) None
- D) Only latency

### Q4. Why run evals against the deployed cloud system?

- A) Local runs are illegal
- B) To skip unit tests
- C) Config, permissions and services can differ from local
- D) It is cheaper

### Q5. The biggest cost driver of most LLM agents is usually:

- A) IAM
- B) S3 storage
- C) Tags
- D) Model tokens

### Q6. An ADR for the agent platform should compare:

- A) Options such as AgentCore, Lambda and ECS with consequences
- B) Team members
- C) Logos
- D) Font sizes

### Q7. An executive summary should include:

- A) Code listings
- B) Problem, results, risks/controls, cost and next step
- C) Only screenshots
- D) Every log line

### Q8. Teardown is complete when:

- A) The tagging API and console checks show no project resources
- B) You close the laptop
- C) You think so
- D) The demo ends

### Q9. A multi-agent answer covers order status and return policy. Which hops are expected?

- A) Only policy_agent
- B) No hops
- C) order_agent and policy_agent
- D) ticket_agent only

### Q10. Why add memory-isolation tests?

- A) Memory is never personal
- B) To prove one user's stored data never reaches another user
- C) To speed up deploys
- D) To reduce tokens

## Hands-on practical

### Capstone 5 acceptance test

Run the acceptance checklist in `capstones/capstone-5/README.md` on a fresh deploy and record evidence in `docs/acceptance.md`, then tear down.

**Steps:**

1. `make deploy && make smoke`.
2. `python evals/run.py --target cloud`.
3. Run the 6 demo scenarios.
4. `make destroy` and the tagging check.

**Check:**

```bash
cat docs/acceptance.md
```

**Pass when:** All must-have requirements pass with evidence, and teardown leaves no tagged resources.
