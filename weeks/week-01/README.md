# Week 01 — Computers, files and the terminal

**Phase:** Phase 1 — Engineering foundations (weeks 1–6)  
**Dates:** Mon 30 Nov 2026 to Sun 06 Dec 2026  
**Time:** Mon–Fri 4 h/day (about 1.5 h study + 2.5 h lab). Sat 6 h (exam + practical + review). Sun 6 h (catch-up, capstone, rest).

## Why this week matters

A Forward Deployed Engineer (FDE) often works inside a customer's servers, containers and
cloud accounts. Most of these places have no graphical screen, only a terminal. You must move
around, read logs and inspect data files fast and safely. This week you set up your computer, learn
the terminal, and create the customer data (Brightline Office Supply) that you use for the full course.

## Learning objectives

At the end of this week, you can:

- Explain what an operating system, a file, a folder and a path are.
- Open a terminal on Windows (WSL Ubuntu) or macOS.
- Move between folders and create, copy, move and delete files with commands.
- Read and count lines in a CSV file with `head`, `tail` and `wc`.
- Join commands with a pipe (`|`) to answer a simple data question.
- Install Python 3, SQLite and VS Code, and build the course database.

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

## Resources (free, official docs first)

- [Microsoft: Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install) — Windows users, read first
- [Ubuntu: The Linux command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners)
- [MIT Missing Semester: The Shell](https://missing.csail.mit.edu/2020/course-shell/)
- [GNU Coreutils manual (ls, cp, wc, sort, cut, uniq)](https://www.gnu.org/software/coreutils/manual/coreutils.html)
- [Visual Studio Code: Getting started](https://code.visualstudio.com/docs/getstarted/getting-started)
- [Python downloads](https://www.python.org/downloads/)

## Plan for the week

| Day | Lab | File |
|---|---|---|
| Monday | Set up your terminal and editor | [labs/day-1.md](labs/day-1.md) |
| Tuesday | Move around and manage files | [labs/day-2.md](labs/day-2.md) |
| Wednesday | Read CSV files from the terminal | [labs/day-3.md](labs/day-3.md) |
| Thursday | Answer data questions with pipes | [labs/day-4.md](labs/day-4.md) |
| Friday | Install Python and SQLite, build the database | [labs/day-5.md](labs/day-5.md) |
| Saturday | Weekly exam + practical | [exam.md](exam.md) — run `python3 scripts/take_exam.py 1` |
| Sunday | Catch-up, notes, capstone work | [../../tracker/progress.md](../../tracker/progress.md) |

## Notes

- The data in `data/` belongs to the fictional customer Brightline Office Supply. Read `data/kb/README.md`.
- If `wsl --install` fails, enable virtualization in your BIOS/UEFI and update Windows.
- Every command in this course works in WSL Ubuntu and in the macOS terminal unless a lab says otherwise.
