# Week 01 exam — answer key

Do not read this file before you take the exam.

## Answers

### Q1 — Answer: D

**Which command shows the folder you are in now?** → pwd

`pwd` means print working directory. `ls` lists files, `cd` changes folder, `whoami` shows the user.

### Q2 — Answer: C

**What does `..` mean in a path?** → The parent folder

`..` is the folder one level above. `.` is the current folder, `~` is home and `/` is root.

### Q3 — Answer: C

**You are in `/home/ana`. Which path is relative?** → data/orders.csv

A relative path does not start with `/` or `~`. It starts from the current folder.

### Q4 — Answer: D

**Which command counts the lines in a file?** → wc -l file

`wc -l` counts lines. `cat -n` adds line numbers but does not give a total.

### Q5 — Answer: A

**What does the pipe symbol `|` do?** → Sends the output of one command to the next command

A pipe connects the output (stdout) of the left command to the input (stdin) of the right command.

### Q6 — Answer: B

**Which command moves changes into the staging area?** → git add

`git add` stages changes. `git commit` saves the staged changes as a commit.

### Q7 — Answer: D

**What does `git status` show?** → Which files are changed, staged or untracked

`git status` reports the state of the working directory and the staging area.

### Q8 — Answer: D

**What is `origin`?** → The default name of the remote repository

`origin` is the usual name for the remote that you cloned from or added first.

### Q9 — Answer: B

**Which file tells Git not to track some files?** → .gitignore

`.gitignore` lists patterns of files that Git must not track.

### Q10 — Answer: B

**Which part of an SSH key pair do you upload to GitHub?** → The public key (.pub)

Upload only the public key. Never share the private key.

## Practical — how to grade it

**Part A:** Region is column 7. One correct answer:

```bash
tail -n +2 data/customers.csv | cut -d, -f7 | sort | uniq -c > ~/fde/notes/region_counts.txt
```

Expected: `202 Central`, `209 East`, `253 South`, `336 West`. Give full marks if the numbers match.

**Part B:** Check on GitHub: the Pull requests tab shows one merged PR; the README renders a table; `.gitignore` contains the four patterns. Full marks if all four are true.
