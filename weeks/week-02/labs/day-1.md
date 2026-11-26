# Week 02 · Day 1 (Monday) — Your first local repository

**Goal:** Configure Git and make your first three commits.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Set your name and email (use the email of your GitHub account later):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   git config --global init.defaultBranch main
   ```

2. Create a project:
   ```bash
   mkdir -p ~/fde/projects/learning-log && cd ~/fde/projects/learning-log
   git init
   ```

3. Create `README.md` with one line: `# Learning log`. Run `git status`.

4. Stage and commit: `git add README.md` then `git commit -m "Add README"`.

5. Add a file `week-01.md` with your week 1 notes. Commit it with the message `Add week 1 notes`.

6. Change README.md (add a sentence). Run `git diff`, then commit with `Describe the project`.

## Check that it works

```bash
git log --oneline | wc -l
```

**Expected result:** `3`

**Done when:** `git log --oneline` shows three commits with clear messages.

[← Back to week 02](../README.md)
