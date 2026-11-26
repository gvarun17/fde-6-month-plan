# Week 02 — Git, GitHub and Markdown

**Phase:** Phase 1 — Engineering foundations (weeks 1–6)  
**Dates:** Mon 07 Dec 2026 to Sun 13 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

An FDE ships code into customer environments, often with other engineers. Git records every
change, so you can review, undo and explain your work. GitHub is also your public portfolio: hiring
managers for FDE roles look at real repositories, not only a resume. Markdown is the format for READMEs,
runbooks and design notes, which FDEs write all the time.

## Learning objectives

At the end of this week, you can:

- Explain what version control is and why engineers use it.
- Create a repository, stage changes and commit them with clear messages.
- Create a GitHub account, connect with an SSH key and push a repository.
- Write a README in Markdown with headings, lists, links, tables and code blocks.
- Create a branch, open a pull request, merge it and fix a simple merge conflict.
- Use `.gitignore` to keep large or private files out of Git.

## Study content

### Version control

**Version control** records changes to files over time. **Git** is the most common tool.
Each saved version is a **commit**. A commit has an ID, an author, a date and a message.
You can compare commits, and you can go back to an old commit. Engineers keep code,
infrastructure files and documentation in Git.

### The three areas of Git

Git has three areas. The **working directory** holds your files as you edit them.
The **staging area** holds the changes that you select with `git add`.
The **repository** holds the commits that you make with `git commit`.
Use `git status` often. It tells you which area each change is in.

### GitHub and remotes

**GitHub** is a website that hosts Git repositories. A copy on GitHub is called a **remote**.
The default remote name is `origin`. `git push` sends your commits to the remote.
`git pull` gets new commits from the remote. Use an **SSH key** to prove who you are.
Never put passwords or keys inside a repository.

### Branches and pull requests

A **branch** is a separate line of work. The main line is usually called `main`.
You create a branch for a new change, commit on it, and then **merge** it into `main`.
On GitHub, a **pull request (PR)** shows the change so that someone can review it before the merge.
A **merge conflict** happens when two branches change the same line. You choose the correct text,
then commit again.

### Markdown

**Markdown** is plain text with simple marks for format. `#` makes a heading. `-` makes a list item.
`**bold**` makes bold text. `[text](url)` makes a link. Three back-ticks start a code block.
Pipes `|` make tables. GitHub shows Markdown files as formatted pages. GitHub also draws
**Mermaid** diagrams inside Markdown code blocks marked `mermaid`.

## Diagrams

### The three areas of Git

```mermaid
flowchart LR
  W["Working directory<br/>(edit files)"] -- "git add" --> S["Staging area"]
  S -- "git commit" --> R["Local repository"]
  R -- "git push" --> G["GitHub (origin)"]
  G -- "git pull" --> W
```

### Branch and merge

```mermaid
gitGraph
  commit id: "init"
  commit id: "add README"
  branch feature-notes
  checkout feature-notes
  commit id: "add notes"
  commit id: "fix typo"
  checkout main
  merge feature-notes
  commit id: "next work"
```

## Resources (free, official docs first)

- [Pro Git book (free)](https://git-scm.com/book/en/v2) — chapters 1–3
- [GitHub Docs: Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world)
- [GitHub Docs: Connecting with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
- [GitHub Docs: Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [Learn Git Branching (interactive)](https://learngitbranching.js.org/)
- [Mermaid documentation](https://mermaid.js.org/intro/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Your first local repository | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Connect to GitHub with SSH and push | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Write a strong README in Markdown | [labs/day-3.md](labs/day-3.md) |
| Thursday | Branches, .gitignore and merge | [labs/day-4.md](labs/day-4.md) |
| Friday | Pull request and merge conflict | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 2` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |
