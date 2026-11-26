# Week 02 · Day 3 (Wednesday) — Write a strong README in Markdown

**Goal:** Use every common Markdown element in one README.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Open `README.md` in VS Code. Press `Ctrl+Shift+V` (`Cmd+Shift+V` on macOS) to see the preview.

2. Add: a level-2 heading `## About me`, a short paragraph, and a bullet list of three goals.

3. Add a link to this course repository and a table:
   ```markdown
   | Week | Topic | Status |
   |---|---|---|
   | 1 | Terminal | Done |
   | 2 | Git | In progress |
   ```

4. Add a code block with the `wc -l` command from week 1.

5. Add a Mermaid diagram:
   ````markdown
   ```mermaid
   flowchart LR
     Learn --> Practice --> Publish
   ```
   ````

6. Commit with `Expand README with Markdown elements` and push. Open the page on GitHub.

## Check that it works

```bash
grep -c '^#' README.md; grep -c 'mermaid' README.md
```

**Expected result:** At least `2` headings and `1` Mermaid block. On GitHub, the table and the diagram display correctly.

**Done when:** GitHub shows your README with a heading, list, link, table, code block and diagram.

[← Back to week 02](../README.md)
