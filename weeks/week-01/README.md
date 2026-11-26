# Week 01 — Terminal, files, Git and GitHub

**Phase:** Phase 1 — Engineering, data and backend foundations (weeks 1–6, intensive)  
**Dates:** Mon 30 Nov 2026 to Sun 06 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

A Forward Deployed Engineer (FDE) often works inside a customer's servers, containers and
cloud accounts. Most of these places have no graphical screen, only a terminal. You must move
around, read logs and inspect data files fast and safely. This week you set up your computer, learn
the terminal, and create the customer data (Brightline Office Supply) that you use for the full course.

An FDE ships code into customer environments, often with other engineers. Git records every
change, so you can review, undo and explain your work. GitHub is also your public portfolio: hiring
managers for FDE roles look at real repositories, not only a resume. Markdown is the format for READMEs,
runbooks and design notes, which FDEs write all the time.

## Learning objectives

At the end of this week, you can:

- Explain what an operating system, a file, a folder and a path are.
- Open a terminal on Windows (WSL Ubuntu) or macOS.
- Move between folders and create, copy, move and delete files with commands.
- Read and count lines in a CSV file with `head`, `tail` and `wc`.
- Join commands with a pipe (`|`) to answer a simple data question.
- Install Python 3, SQLite and VS Code, and build the course database.
- Explain what version control is and why engineers use it.
- Create a repository, stage changes and commit them with clear messages.
- Create a GitHub account, connect with an SSH key and push a repository.
- Write a README in Markdown with headings, lists, links, tables and code blocks.
- Create a branch, open a pull request, merge it and fix a simple merge conflict.
- Use `.gitignore` to keep large or private files out of Git.

## Study content

### What a computer does with data

A computer stores data in **files**. A file has a name and a type, for example `orders.csv`.
Files are kept in **folders** (also called directories). Folders can contain other folders.
The **operating system** (Windows, macOS, Linux) manages the files, the programs and the hardware.
A **program** reads files, changes data and writes new files.

### Paths

A **path** tells the computer where a file is. Example: `/home/ana/fde/data/orders.csv`.
An **absolute path** starts at the top folder (`/`). A **relative path** starts at your current folder.
Example: if you are in `/home/ana/fde`, the relative path `data/orders.csv` finds the same file.
The symbol `~` means your home folder. The symbol `.` means "this folder". The symbol `..` means
"the parent folder".

### The terminal and the shell

The **terminal** is a window where you type commands. The **shell** is the program that reads your
commands and runs them. On Linux the shell is usually `bash`. On macOS it is `zsh`. Both accept the
same basic commands. A command has a name, options and arguments: `ls -l data` means
"list (`ls`), in long format (`-l`), the folder `data`".
On Windows, use **WSL** (Windows Subsystem for Linux). WSL gives you a real Ubuntu Linux terminal.
It is free and it is the same environment that most data and cloud jobs use.

### Text files and CSV files

A **CSV** file (comma-separated values) is a text file that holds a table. The first line is the
**header** with the column names. Each next line is one **row**. A comma separates the values.
Customers often send data as CSV exports. Every tool can read them: spreadsheets, SQL databases,
Python and data pipelines.

### Pipes and redirection

A **pipe** (`|`) sends the output of one command into the next command.
Example: `cut -d, -f5 orders.csv | sort | uniq -c` takes column 5, sorts it, and counts each value.
**Redirection** (`>`) writes output to a file instead of the screen. `>>` adds to the end of a file.
Pipes let you answer data questions with small commands joined together.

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

### Folder tree for this course

```mermaid
graph TD
  H["~ (home folder)"] --> C["fde"]
  C --> R["repo (this Git repository)"]
  C --> N["notes"]
  C --> P["projects"]
  R --> D["data/ (CSV files, shop.db)"]
  R --> S["scripts/"]
  R --> W["weeks/week-01 ... week-26"]
```

### How a pipe works

```mermaid
flowchart LR
  A["cut -d, -f5 orders.csv<br/>(take column 5)"] -->|text| B["sort<br/>(put same values together)"]
  B -->|text| C["uniq -c<br/>(count each value)"]
  C --> D["screen or > file.txt"]
```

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

- [Microsoft: Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install) — Windows users, read first
- [Ubuntu: The Linux command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners)
- [MIT Missing Semester: The Shell](https://missing.csail.mit.edu/2020/course-shell/)
- [GNU Coreutils manual (ls, cp, wc, sort, cut, uniq)](https://www.gnu.org/software/coreutils/manual/coreutils.html)
- [Visual Studio Code: Getting started](https://code.visualstudio.com/docs/getstarted/getting-started)
- [Python downloads](https://www.python.org/downloads/)
- [Pro Git book (free)](https://git-scm.com/book/en/v2) — chapters 1–3
- [GitHub Docs: Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world)
- [GitHub Docs: Connecting with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
- [GitHub Docs: Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [Learn Git Branching (interactive)](https://learngitbranching.js.org/)
- [Mermaid documentation](https://mermaid.js.org/intro/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Set up your terminal and editor · Move around and manage files | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Read CSV files from the terminal · Answer data questions with pipes | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Install Python and SQLite, build the database · Your first local repository | [labs/day-3.md](labs/day-3.md) |
| Thursday | Connect to GitHub with SSH and push · Write a strong README in Markdown | [labs/day-4.md](labs/day-4.md) |
| Friday | Branches, .gitignore and merge · Pull request and merge conflict | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 1` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- **Intensive week.** This week holds two weeks of the original plan. Each day has a Part A and a Part B (about 5 hours together). Use Sunday for overflow, and skip the optional reading in the resources if you run late.
- The data in `data/` belongs to the fictional customer Brightline Office Supply. Read `data/kb/README.md`.
- If `wsl --install` fails, enable virtualization in your BIOS/UEFI and update Windows.
- Every command in this course works in WSL Ubuntu and in the macOS terminal unless a lab says otherwise.
