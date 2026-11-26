# Week 02 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: B

**Which command moves changes into the staging area?** → git add

`git add` stages changes. `git commit` saves the staged changes as a commit.

### Q2 — Answer: B

**What does `git status` show?** → Which files are changed, staged or untracked

`git status` reports the state of the working directory and the staging area.

### Q3 — Answer: B

**What is `origin`?** → The default name of the remote repository

`origin` is the usual name for the remote that you cloned from or added first.

### Q4 — Answer: A

**Which file tells Git not to track some files?** → .gitignore

`.gitignore` lists patterns of files that Git must not track.

### Q5 — Answer: B

**Which part of an SSH key pair do you upload to GitHub?** → The public key (.pub)

Upload only the public key. Never share the private key.

### Q6 — Answer: D

**What causes a merge conflict?** → Two branches change the same lines differently

Git cannot decide which version to keep, so you must choose.

### Q7 — Answer: D

**Which Markdown makes a link?** → [text](url)

Markdown links use square brackets for the text and parentheses for the URL.

### Q8 — Answer: A

**What is a pull request?** → A proposal on GitHub to merge one branch into another, with review

A PR shows the diff and lets people review before the merge.

### Q9 — Answer: A

**Which commit message is best?** → Add SQL query for monthly revenue

A good message says what changed, in the imperative mood.

### Q10 — Answer: B

**Which command creates a new branch and switches to it?** → git switch -c x

`git switch -c` creates and switches. `git checkout -b` does the same in older Git.

## Practical — how to grade it

Check on GitHub: the Pull requests tab shows one merged PR; the README renders a table; `.gitignore` contains the four patterns. Full marks if all four are true.
