# Week 01 exam — Terminal, files, Git and GitHub

Answer the 10 questions first. Then do the practical task. Pass mark: 70%.

Run it in the terminal: `python3 scripts/take_exam.py 1`

## Multiple-choice questions

### Q1. Which command shows the folder you are in now?

- A) ls
- B) whoami
- C) cd
- D) pwd

### Q2. What does `..` mean in a path?

- A) The home folder
- B) The root folder
- C) The parent folder
- D) The current folder

### Q3. You are in `/home/ana`. Which path is relative?

- A) ~/data
- B) /home/ana/data
- C) data/orders.csv
- D) /data

### Q4. Which command counts the lines in a file?

- A) head -n file
- B) cat -n file
- C) sort -c file
- D) wc -l file

### Q5. What does the pipe symbol `|` do?

- A) Sends the output of one command to the next command
- B) Writes output to a file
- C) Deletes a file
- D) Runs two commands at the same time

### Q6. Which command moves changes into the staging area?

- A) git push
- B) git add
- C) git commit
- D) git log

### Q7. What does `git status` show?

- A) The commit history
- B) Your SSH key
- C) The remote URL
- D) Which files are changed, staged or untracked

### Q8. What is `origin`?

- A) A GitHub user
- B) The first commit
- C) The main branch
- D) The default name of the remote repository

### Q9. Which file tells Git not to track some files?

- A) .git/HEAD
- B) .gitignore
- C) .gitconfig
- D) README.md

### Q10. Which part of an SSH key pair do you upload to GitHub?

- A) The private key
- B) The public key (.pub)
- C) Both keys
- D) Your passphrase

## Hands-on practical

### Customers per region + Publish a portfolio skeleton

**Part A — Customers per region:** Use only terminal commands. Count how many customers live in each region. Save the result to `~/fde/notes/region_counts.txt`.

**Part B — Publish a portfolio skeleton:** Create a public GitHub repository named `fde-portfolio`. You will use it for all capstone projects.

**Steps:**

1. (A) Find the column number of `region` in `data/customers.csv`.
2. (A) Skip the header, cut the region column, sort, and count.
3. (A) Redirect the output to the file.
4. (A) Show the file with `cat`.
5. (B) Create the repo locally with `git init`.
6. (B) Add `README.md` with: your name, a one-paragraph summary, a 'Projects' table (empty rows for 5 capstones), and contact links.
7. (B) Add a `.gitignore` that ignores `*.db`, `.env`, `__pycache__/` and `.ipynb_checkpoints/`.
8. (B) Make at least 3 commits. Use one branch and merge it with a pull request on GitHub.
9. (B) Push to GitHub.

**Check:**

```bash
# Part A
cat ~/fde/notes/region_counts.txt
# Part B
git log --oneline | wc -l   # 3 or more
git ls-files                 # README.md and .gitignore are tracked
```

**Pass when:** Part A: The file shows Central 202, East 209, South 253 and West 336. Part B: The repository is public on GitHub, has 3+ commits, a merged PR, and a README with a table.
