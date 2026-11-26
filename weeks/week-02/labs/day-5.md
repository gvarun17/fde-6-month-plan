# Week 02 · Day 5 (Friday) — Pull request and merge conflict

**Goal:** Open a pull request on GitHub and resolve a merge conflict.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create branch `update-goals`. Change the first goal line in README.md. Commit and push: `git push -u origin update-goals`.

2. On GitHub, click **Compare & pull request**. Write a title and a description. Do **not** merge yet.

3. Back in the terminal: `git switch main`. Change the **same** goal line in a different way. Commit and push.

4. On GitHub the PR now says it has conflicts. In the terminal:
   ```bash
   git switch update-goals
   git merge main
   ```

5. Open README.md. Find the `<<<<<<<`, `=======` and `>>>>>>>` markers. Keep the correct text. Delete the markers.

6. `git add README.md`, `git commit -m "Resolve conflict in goals"`, `git push`. Merge the PR on GitHub. Then `git switch main && git pull`.

## Check that it works

```bash
git log --oneline --graph -8
```

**Expected result:** A graph that shows the branch, the conflict-resolution commit and the merge into main.

**Done when:** The PR shows **Merged** on GitHub and local `main` matches GitHub.

[← Back to week 02](../README.md)
