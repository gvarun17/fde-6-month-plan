# Week 01 · Day 3 (Wednesday) — Install Python and SQLite, build the database · Your first local repository

**Goal:** Part A: Install the core tools and create the course database `data/shop.db`. Part B: Configure Git and make your first three commits.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Install Python and SQLite, build the database]** **Ubuntu/WSL:** `sudo apt install -y python3 python3-pip python3-venv sqlite3 git`.
   **macOS:** install Homebrew from https://brew.sh, then `brew install python sqlite git`.

2. Check versions: `python3 --version`, `sqlite3 --version`, `git --version`.

3. (Optional) Make the data again from the script. It gives the same data every time:
   ```bash
   cd ~/fde/repo
   python3 scripts/make_data.py
   ```

4. Build the SQLite database from the CSV files:
   ```bash
   python3 scripts/build_db.py
   ```

5. Ask the database a question:
   ```bash
   sqlite3 data/shop.db "SELECT status, COUNT(*) FROM orders GROUP BY status;"
   ```

6. **[Part B — Your first local repository]** Set your name and email (use the email of your GitHub account later):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   git config --global init.defaultBranch main
   ```

7. Create a project:
   ```bash
   mkdir -p ~/fde/projects/learning-log && cd ~/fde/projects/learning-log
   git init
   ```

8. Create `README.md` with one line: `# Learning log`. Run `git status`.

9. Stage and commit: `git add README.md` then `git commit -m "Add README"`.

10. Add a file `week-01.md` with your week 1 notes. Commit it with the message `Add week 1 notes`.

11. Change README.md (add a sentence). Run `git diff`, then commit with `Describe the project`.

## Check that it works

```bash
# Part A
sqlite3 data/shop.db "SELECT COUNT(*) FROM orders;"
# Part B
git log --oneline | wc -l
```

**Expected result:** Part A: `5000` Part B: `3`

**Done when:** Part A: Python 3, SQLite and Git print a version, and the database returns 5000 orders. Part B: `git log --oneline` shows three commits with clear messages.

[← Back to week 01](../README.md)
