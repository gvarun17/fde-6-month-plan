# Week 02 · Day 4 (Thursday) — Branches, .gitignore and merge

**Goal:** Work on a branch, ignore files, and merge into main.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create and switch to a branch: `git switch -c add-data-folder`.

2. Create a folder and a large dummy file:
   ```bash
   mkdir data && seq 1 100000 > data/big.csv
   ```

3. Create `.gitignore` with these lines:
   ```
   data/*.csv
   *.db
   .env
   ```

4. Run `git status`. `big.csv` must not appear. Commit `.gitignore` with `Ignore data files`.

5. Switch back and merge:
   ```bash
   git switch main
   git merge add-data-folder
   git push
   ```

6. Delete the branch: `git branch -d add-data-folder`.

## Check that it works

```bash
git check-ignore data/big.csv && git log --oneline -1
```

**Expected result:** `data/big.csv` is printed (it is ignored), then the last commit `Ignore data files`.

**Done when:** `.gitignore` is on GitHub and `big.csv` is not.

[← Back to week 02](../README.md)
