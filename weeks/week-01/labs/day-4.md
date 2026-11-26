# Week 01 · Day 4 (Thursday) — Connect to GitHub with SSH and push · Write a strong README in Markdown

**Goal:** Part A: Create a GitHub account and push your repository. Part B: Use every common Markdown element in one README.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. **[Part A — Connect to GitHub with SSH and push]** Create a free account at https://github.com. Use a professional user name (for example `firstname-lastname`).

2. Create an SSH key and copy the public part:
   ```bash
   ssh-keygen -t ed25519 -C "you@example.com"
   cat ~/.ssh/id_ed25519.pub
   ```
   Press Enter to accept the default file. Set a passphrase.

3. On GitHub: Settings → SSH and GPG keys → New SSH key. Paste the public key (the `.pub` text only).

4. Test: `ssh -T git@github.com`. Type `yes` the first time.

5. On GitHub create a new **empty** repository named `learning-log` (no README).

6. Connect and push:
   ```bash
   git remote add origin git@github.com:<your-user>/learning-log.git
   git push -u origin main
   ```

7. **[Part B — Write a strong README in Markdown]** Open `README.md` in VS Code. Press `Ctrl+Shift+V` (`Cmd+Shift+V` on macOS) to see the preview.

8. Add: a level-2 heading `## About me`, a short paragraph, and a bullet list of three goals.

9. Add a link to this course repository and a table:
   ```markdown
   | Week | Topic | Status |
   |---|---|---|
   | 1 | Terminal | Done |
   | 2 | Git | In progress |
   ```

10. Add a code block with the `wc -l` command from week 1.

11. Add a Mermaid diagram:
   ````markdown
   ```mermaid
   flowchart LR
     Learn --> Practice --> Publish
   ```
   ````

12. Commit with `Expand README with Markdown elements` and push. Open the page on GitHub.

## Check that it works

```bash
# Part A
ssh -T git@github.com; git remote -v
# Part B
grep -c '^#' README.md; grep -c 'mermaid' README.md
```

**Expected result:** Part A: `Hi <your-user>! You've successfully authenticated...` and two `origin` lines. Part B: At least `2` headings and `1` Mermaid block. On GitHub, the table and the diagram display correctly.

**Done when:** Part A: Your three commits are visible on github.com in the `learning-log` repository. Part B: GitHub shows your README with a heading, list, link, table, code block and diagram.

[← Back to week 01](../README.md)
