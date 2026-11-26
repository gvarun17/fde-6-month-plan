# Prompt used to generate this plan

The original template was filled in with the learner's answers. The target role was fixed to Forward Deployed Engineer (FDE) at the learner's request. Task 1 still compares FDE with other roles and confirms the choice with data.

```text
ROLE
You are a senior tech career advisor and curriculum designer. You know the
current job market, hiring trends, and how entry-level candidates get hired.

CONTEXT
- I am new to the tech industry. Assume I know nothing (zero coding, zero
  Linux, zero cloud).
- I have 6 months. I can study about 4 hours per weekday and 6 hours per
  weekend day (about 32 hours per week).
- My location / target job market: United States. Remote OK: YES.
- Budget for certifications and courses: ₹40,000 (about US$450).
- Target role: Forward Deployed Engineer (FDE). Generate learning content from
  zero to everything in six months.
- LLM labs: free/local first (Ollama, free API tiers); Amazon Bedrock optional
  and cost-marked.

TASK 1 — MARKET ANALYSIS (research first, then answer)
1. Search for current (last 6 months) data on the tech job market for
   entry-level / fresher roles in my market. Use job-board data, hiring
   reports and salary guides. Cite every source with a link and date.
2. Compare at least 5 candidate roles (for example: Cloud/DevOps, Data
   Analyst, Data Engineer, Software Engineer, Cybersecurity Analyst,
   AI/ML Engineer, QA Automation). For each role, give:
   - entry-level demand (number of openings or trend)
   - entry-level salary range in my market
   - how realistic it is to be interview-ready from zero in 6 months
   - AI-automation risk and 3–5 year outlook
   Put this in a table.
3. Recommend ONE primary role. Explain why in 5–8 short bullet points.
   Name one backup role that shares most of the same skills.

TASK 2 — LEARNING PLAN
1. List every technology to learn for the chosen role, in learning order.
   Group them into phases. For each item, say why the job needs it.
2. Give a week-by-week timeline for 26 weeks. Include a Gantt chart in
   Mermaid syntax.
3. For each week, give:
   - learning objectives (what I can do at the end of the week)
   - study content: short explanations of each concept, plus the best
     free resources (official docs first) with links
   - 5 daily labs (Mon–Fri). Each lab has: goal, step-by-step
     instructions, a command or check that proves it works, and a
     "done when" line
   - a weekly exam (Saturday): 10 multiple-choice questions with answer
     key and explanations, plus 1 hands-on practical task
4. Write explanations in simple, short sentences (ASD-STE100 Simplified
   Technical English style). Include a diagram (Mermaid) for each
   major concept.

TASK 3 — CERTIFICATIONS
List 2–3 certifications that employers in my market value for this role
and that a beginner can pass within the 6 months. For each one: exam code
(verify it is current), cost, format, which week to take it, and a study
plan for it. Say which ones to skip and why.

TASK 4 — CAPSTONE PROJECTS
Design 3–4 portfolio projects that get more advanced over time, one at the
end of each phase. For each project: problem statement, architecture
diagram (Mermaid), tech used, requirements, stretch goals, how to show it
on GitHub and on a resume, and interview questions it prepares me for.

TASK 5 — INTERVIEW READINESS
For the last 2 weeks: a resume template, a LinkedIn/GitHub checklist,
the top 50 technical interview questions with model answers, 10
troubleshooting scenarios, 5 behavioral questions with STAR answers, and
a job-application strategy for my market.

OUTPUT FORMAT — GIT REPOSITORY
Create everything as a Git repository with this structure:

README.md                 overview, chosen role, Mermaid roadmap, how to use
PROMPT.md                 this prompt
market-analysis.md        Task 1 findings with sources
roadmap/timeline.md       technology list + 26-week timeline
certifications.md         Task 3
weeks/week-01/ … week-26/
  README.md               study content and resources
  labs/day-1.md … day-5.md
  exam.md                 questions (no answers)
  exam-answers.md         answer key with explanations
capstones/capstone-1/ … capstone-4/README.md
interview/                Task 5 material
tracker/progress.md       checkbox tracker for every week, lab and exam
scripts/take_exam.py      runs a weekly exam in the terminal, grades it,
                          and saves the score to tracker/scores.csv

Rules:
- Initialize the repo with git and make clear commits per phase.
- Every lab must work on a free or low-cost setup. Mark any step that can
  cost money and include clean-up steps for cloud resources.
- Do not skip weeks or say "similar to above". Write every week in full.
- When done, give me the repo as a downloadable zip and a short summary
  of the chosen role, the timeline and the certification dates.
```
