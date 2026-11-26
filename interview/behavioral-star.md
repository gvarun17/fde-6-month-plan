# 5 behavioral questions with STAR answers

These model answers use the course capstones. Rewrite them with your own real details and numbers. Keep each one under 2 minutes. Always say clearly that the work was a project, and focus on your decisions.

---

## 1. "Tell me about a time you owned something end to end."

**Situation:** In my Support Copilot project, I wanted a system a real support team could use, not only a demo.
**Task:** Deliver it end to end: retrieval, tools, safety, UI, evaluation and documentation.
**Action:** I wrote acceptance criteria first, for example "policy answers must cite the source; tickets only after approval". I built the RAG pipeline and the tool-using agent, connected it to my own integration API, and added a Streamlit UI that shows sources and steps. I also built an evaluation gate in CI and wrote a design document with a cost table and a security FAQ.
**Result:** The gate passes at hit rate@3 ≥ 0.9, answer accuracy ≥ 0.8 and 5/5 attack cases. A friend with no technical background used the UI without help, and the project is the first pinned repository on my GitHub.
**Lesson:** Defining "done" with testable criteria at the start saved me from endless tweaking.

## 2. "Tell me about a time you worked with ambiguity."

**Situation:** In a discovery role-play, the "VP of Operations" said only: "Our support team is drowning. We need AI."
**Task:** Turn this into a scope that someone could build and measure.
**Action:** I asked open questions about volume, top ticket types, current tools, data access and how they measure success. I found that most tickets were order-status and returns questions. I proposed an MVP for those two types only, with non-goals (no refunds, no legal questions) and three measurable criteria.
**Result:** A one-page scope with a 2-week pilot plan and metrics, such as first response time and handover rate, that the "VP" agreed to.
**Lesson:** In ambiguous situations, narrowing the problem is more valuable than adding features.

## 3. "Tell me about a disagreement with a stakeholder."

**Situation:** While I built the integration service, I found that 171 of 248 Same Day orders were for cities where the written policy says Same Day is not available.
**Task:** Decide what to do with data that contradicts the customer's own rules.
**Action:** The quick option was to "correct" the data in the pipeline, and I chose not to do it. I kept the data, added a quality check that flags the rows as a warning, and wrote a short finding with the number, the possible causes (an outdated policy or a checkout bug), and a question for the owner. I documented it in the runbook as a known issue.
**Result:** The pipeline stays honest. The decision belongs to the right person, and the report makes the gap visible on every run.
**Lesson:** Never fix customer data silently. Make the problem visible and give the decision to its owner.

## 4. "Tell me about a failure."

**Situation:** During an incident drill on my own stack, the copilot started giving poor answers after I switched embedding providers.
**Task:** Restore quality and understand why my safeguards did not catch it.
**Action:** I checked the traces and saw low retrieval similarity. I found that the query embeddings came from the new model while the index still used the old one. I rebuilt the index, then added two protections: the index stores its embedding-model name and the service refuses to start on a mismatch, and the CI eval gate runs on any change to model settings.
**Result:** Quality came back to the baseline, and the same mistake now fails fast in CI instead of in production. I wrote a blameless postmortem with these two action items.
**Lesson:** If a failure is possible, make it loud and early.

## 5. "Tell me about your biggest impact."

**Situation:** I wanted to prove that I could take an AI system to production in a customer's cloud, not only on my laptop.
**Task:** Deploy the copilot to AWS with automation, security and a known cost, and make it removable.
**Action:** I wrote all infrastructure in Terraform. I deployed through GitHub Actions with OIDC (no stored keys) and gave the Lambda role access to only one S3 prefix, one SSM path, two tables and one model. I added JWT authentication, an error alarm and a budget. I documented the cost per 1,000 chats.
**Result:** Every merge deploys automatically with a smoke test. A full redeploy from a fresh clone takes under 30 minutes, teardown leaves zero tagged resources, and the test cost stayed within a few dollars.
**Lesson:** Customers trust systems they can see, operate and remove, so the documentation and teardown are part of the product.
