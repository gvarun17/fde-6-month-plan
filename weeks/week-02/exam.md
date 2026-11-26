# Week 02 exam — Git, GitHub and Markdown

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 2`

## Multiple-choice questions

### Q1. Which command moves changes into the staging area?

- A) git log
- B) git add
- C) git push
- D) git commit

### Q2. What does `git status` show?

- A) The commit history
- B) Which files are changed, staged or untracked
- C) The remote URL
- D) Your SSH key

### Q3. What is `origin`?

- A) The main branch
- B) The default name of the remote repository
- C) A GitHub user
- D) The first commit

### Q4. Which file tells Git not to track some files?

- A) .gitignore
- B) README.md
- C) .gitconfig
- D) .git/HEAD

### Q5. Which part of an SSH key pair do you upload to GitHub?

- A) The private key
- B) The public key (.pub)
- C) Both keys
- D) Your passphrase

### Q6. What causes a merge conflict?

- A) The remote is offline
- B) A branch has too many commits
- C) A file is in .gitignore
- D) Two branches change the same lines differently

### Q7. Which Markdown makes a link?

- A) {text}(url)
- B) <link>url</link>
- C) (text)[url]
- D) [text](url)

### Q8. What is a pull request?

- A) A proposal on GitHub to merge one branch into another, with review
- B) A request to delete a branch
- C) A request for repository access
- D) A `git pull` command

### Q9. Which commit message is best?

- A) Add SQL query for monthly revenue
- B) update
- C) asdf
- D) stuff

### Q10. Which command creates a new branch and switches to it?

- A) git merge x
- B) git switch -c x
- C) git branch -d x
- D) git checkout main

## Hands-on practical

### Publish a portfolio skeleton

Create a public GitHub repository named `fde-portfolio`. You will use it for all capstone projects.

**Steps:**

1. Create the repo locally with `git init`.
2. Add `README.md` with: your name, a one-paragraph summary, a 'Projects' table (empty rows for 4 capstones), and contact links.
3. Add a `.gitignore` that ignores `*.db`, `.env`, `__pycache__/` and `.ipynb_checkpoints/`.
4. Make at least 3 commits. Use one branch and merge it with a pull request on GitHub.
5. Push to GitHub.

**Check:**

```bash
git log --oneline | wc -l   # 3 or more
git ls-files                 # README.md and .gitignore are tracked
```

**Pass when:** The repository is public on GitHub, has 3+ commits, a merged PR, and a README with a table.
