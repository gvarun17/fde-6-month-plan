# Week 24 exam — FDE craft: discovery, scoping, delivery and debugging (+ AWS Developer Associate)

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 24`

## Multiple-choice questions

### Q1. What is the main goal of discovery?

- A) Find the real problem, its cost and how success is measured
- B) Get the budget
- C) Write code fast
- D) Show the product

### Q2. Which is a good acceptance criterion?

- A) It uses AI
- B) Users like it
- C) Given an order ID, the copilot returns status in < 3 s for 95% of requests
- D) The copilot is fast

### Q3. Why write non-goals?

- A) To list bugs
- B) To prevent scope creep and set expectations
- C) They are legally required
- D) To look complete

### Q4. In a decomposition interview, the first step is:

- A) Clarify goal, users and constraints
- B) Draw the architecture
- C) Pick a model
- D) Write code

### Q5. A customer sends a vague bug report. First step?

- A) Rewrite the module
- B) Blame the network
- C) Close the ticket
- D) Reproduce the problem and collect logs

### Q6. Bad news (a delay) should be communicated:

- A) At the deadline
- B) Early, with impact and a plan
- C) Never
- D) Only by email to your manager

### Q7. What does RACI define?

- A) Costs
- B) Risk levels
- C) Who is Responsible, Accountable, Consulted, Informed
- D) API routes

### Q8. An FDE notices that five customers need the same feature. What should they do?

- A) Ignore it
- B) Give structured feedback to the product team
- C) Build it secretly for each
- D) Charge extra

### Q9. The customer asks for a new feature mid-pilot. Correct process?

- A) Build it at once
- B) Use the change-request process: impact on scope, time and risk
- C) Refuse always
- D) Ignore the request

### Q10. When you do not know an answer in a customer meeting:

- A) Say you will find out and give a date
- B) Say it is impossible
- C) Change the topic
- D) Guess confidently

## Hands-on practical

### Mock decomposition with a written follow-up

Do one 45-minute mock decomposition with a friend or mentor playing the customer and interviewer (prompt: "A national pharmacy chain wants AI to help pharmacists answer insurance coverage questions."). Then send a follow-up email that summarizes the problem, the MVP, the architecture and the next steps.

**Steps:**

1. Record the session (with permission).
2. Ask at least 6 clarifying questions.
3. Write the follow-up within 1 hour.
4. Ask for feedback on 3 points.

**Check:**

```bash
ls mock/ && wc -w mock/follow-up.md
```

**Pass when:** Recording or notes, a follow-up of 200–400 words, and written feedback.
