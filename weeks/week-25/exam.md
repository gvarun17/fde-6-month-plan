# Week 25 exam — Interview readiness I: resume, portfolio and technical rounds

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 25`

## Multiple-choice questions

### Q1. The best resume project bullet:

- A) Used Python
- B) Worked on AI stuff
- C) Learned many tools
- D) Built a RAG copilot; eval gate 95% hit@3; deploys in 8 min with OIDC CI/CD

### Q2. A recruiter opens your repo. The first screen should show:

- A) Old commits
- B) License text
- C) The .gitignore
- D) A pitch, architecture diagram and demo

### Q3. Which pattern finds the top 5 most frequent items efficiently?

- A) Brute force sort of all pairs
- B) Hash map count + heap of size 5
- C) Stack
- D) Binary search

### Q4. Sliding window is useful for:

- A) Longest substring or subarray with a condition
- B) Sorting
- C) Tree depth
- D) Shortest path in a graph

### Q5. BFS on an unweighted graph gives:

- A) A random path
- B) The longest path
- C) The shortest path in number of edges
- D) A sorted list

### Q6. In a coding interview, after you write code you should:

- A) Ask for the answer
- B) Stop talking
- C) Test with examples and edge cases, then state complexity
- D) Delete it

### Q7. In an AI-allowed round, interviewers mostly watch:

- A) Nothing
- B) Which tool you use
- C) How you plan, verify and explain AI output
- D) Typing speed

### Q8. A secret is found in a repo's history. What do you do?

- A) Ignore it
- B) Make the repo private only
- C) Delete the file only
- D) Rotate the secret and remove it from history

### Q9. What is the time complexity of `x in my_set` in Python (average)?

- A) O(1)
- B) O(log n)
- C) O(n)
- D) O(n²)

### Q10. In a practical round with 60 minutes, the first 5 minutes should go to:

- A) Writing the Dockerfile
- B) Clarifying requirements and planning
- C) Reading Twitter
- D) Choosing colors

## Hands-on practical

### Portfolio review by a peer

Ask an engineer (or a mentor community) to review your resume and one capstone repo for 20 minutes. Collect feedback in writing and fix the top 3 issues.

**Steps:**

1. Send the resume PDF and repo link with 3 specific questions.
2. Record the feedback.
3. Fix the top 3 issues.
4. Write what you changed.

**Check:**

```bash
cat interview/peer-review.md
```

**Pass when:** A written review with 3 fixed issues and links to the commits.
