# Week 01 · Day 5 (Friday) — Branches, .gitignore and merge · Pull request and merge conflict

**Goal:** Part A: Work on a branch, ignore files, and merge into main. Part B: Open a pull request on GitHub and resolve a merge conflict.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Branches, .gitignore and merge]** Create and switch to a branch: `git switch -c add-data-folder`.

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

7. **[Part B — Pull request and merge conflict]** Create branch `update-goals`. Change the first goal line in README.md. Commit and push: `git push -u origin update-goals`.

8. On GitHub, click **Compare & pull request**. Write a title and a description. Do **not** merge yet.

9. Back in the terminal: `git switch main`. Change the **same** goal line in a different way. Commit and push.

10. On GitHub the PR now says it has conflicts. In the terminal:
   ```bash
   git switch update-goals
   git merge main
   ```

11. Open README.md. Find the `<<<<<<<`, `=======` and `>>>>>>>` markers. Keep the correct text. Delete the markers.

12. `git add README.md`, `git commit -m "Resolve conflict in goals"`, `git push`. Merge the PR on GitHub. Then `git switch main && git pull`.

## Check that it works

```bash
# Part A
git check-ignore data/big.csv && git log --oneline -1
# Part B
git log --oneline --graph -8
```

**Expected result:** Part A: `data/big.csv` is printed (it is ignored), then the last commit `Ignore data files`. Part B: A graph that shows the branch, the conflict-resolution commit and the merge into main.

**Done when:** Part A: `.gitignore` is on GitHub and `big.csv` is not. Part B: The PR shows **Merged** on GitHub and local `main` matches GitHub.

[← Back to week 01](../README.md)
