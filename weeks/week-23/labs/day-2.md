# Week 23 · Day 2 (Tuesday) — Deploy with scripts and IaC

**Goal:** Make deploy and destroy one command each.

> 💲 **Cost warning:** Uses AWS (💲). Expected cost for the whole lab: under $1 if you follow the clean-up steps. Check the pricing page for each service first, and keep your budget alerts on.

## Steps

1. `make deploy`: build and push the image, create/update the Runtime, Gateway targets, Memory, guardrail version and KB sync, using Terraform where supported and scripts (SDK/CLI) for the rest. Tag all resources `project=brightline-ops-copilot`.

2. `make smoke`: 3 invocations (policy, order, approval resume) with pass/fail.

3. `make destroy`: delete everything in the right order, then list tagged resources.

4. Run deploy → smoke → destroy → deploy again to prove it is repeatable.

## Check that it works

```bash
make deploy && make smoke
```

**Expected result:** All smoke tests pass on a fresh deploy.

## Clean-up

- `make destroy` at the end of the week; confirm with the tagging API (lab 5).

**Done when:** Deploy and destroy are reproducible with one command each.

[← Back to week 23](../README.md)
