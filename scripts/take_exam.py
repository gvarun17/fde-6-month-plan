#!/usr/bin/env python3
"""Run a weekly exam in the terminal, grade it, and save the score.

Usage:
    python3 scripts/take_exam.py 7          # take the week 7 exam
    python3 scripts/take_exam.py 7 --review # show answers after each question
    python3 scripts/take_exam.py --scores   # show all saved scores

The script reads:
    weeks/week-NN/exam.md          (questions)
    weeks/week-NN/exam-answers.md  (answer key)
It appends one row to tracker/scores.csv.
Only the Python standard library is used.
"""
import argparse
import csv
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCORES = ROOT / "tracker" / "scores.csv"
PASS_MARK = 70  # percent

Q_RE = re.compile(r"^### Q(\d+)\.\s*(.+)$")
OPT_RE = re.compile(r"^- ([A-D])\)\s*(.+)$")
ANS_RE = re.compile(r"^### Q(\d+)\s*[—-]\s*Answer:\s*([A-D])\s*$")


def parse_questions(path):
    questions, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = Q_RE.match(line.strip())
        if m:
            cur = {"n": int(m.group(1)), "text": m.group(2), "options": []}
            questions.append(cur)
            continue
        m = OPT_RE.match(line.strip())
        if m and cur is not None:
            cur["options"].append((m.group(1), m.group(2)))
    return questions


def parse_answers(path):
    answers, expl, cur = {}, {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ANS_RE.match(line.strip())
        if m:
            cur = int(m.group(1))
            answers[cur] = m.group(2)
            expl[cur] = []
            continue
        if line.startswith("## "):
            cur = None
        if cur is not None and line.strip():
            expl[cur].append(line.strip())
    return answers, {k: " ".join(v) for k, v in expl.items()}


def ask(prompt, valid):
    while True:
        try:
            a = input(prompt).strip().upper()
        except EOFError:
            print()
            sys.exit("Input ended. Exam not saved.")
        if a in valid:
            return a
        print(f"  Type one of: {', '.join(sorted(valid))}")


def save(week, score, total, practical):
    SCORES.parent.mkdir(exist_ok=True)
    new = not SCORES.exists()
    pct = round(100 * score / total, 1) if total else 0.0
    with open(SCORES, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "week", "score", "total", "percent", "passed", "practical_done"])
        w.writerow([dt.datetime.now().isoformat(timespec="seconds"), week, score, total, pct,
                    "yes" if pct >= PASS_MARK else "no", practical])
    return pct


def show_scores():
    if not SCORES.exists():
        print("No scores yet. Take an exam first.")
        return
    with open(SCORES, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"{'date':20} {'week':>4} {'score':>7} {'pct':>6} pass practical")
    for r in rows:
        print(f"{r['date']:20} {r['week']:>4} {r['score'] + '/' + r['total']:>7} "
              f"{r['percent']:>6} {r['passed']:4} {r['practical_done']}")


def main():
    ap = argparse.ArgumentParser(description="Take a weekly exam.")
    ap.add_argument("week", nargs="?", type=int, help="week number, 1-26")
    ap.add_argument("--review", action="store_true", help="show the answer after each question")
    ap.add_argument("--scores", action="store_true", help="print saved scores and exit")
    args = ap.parse_args()

    if args.scores:
        show_scores()
        return
    if args.week is None or not 1 <= args.week <= 26:
        ap.error("give a week number from 1 to 26")

    folder = ROOT / "weeks" / f"week-{args.week:02d}"
    qfile, afile = folder / "exam.md", folder / "exam-answers.md"
    for p in (qfile, afile):
        if not p.exists():
            sys.exit(f"Missing file: {p.relative_to(ROOT)}")

    questions = parse_questions(qfile)
    answers, expl = parse_answers(afile)
    if not questions:
        sys.exit("No questions found. Check the exam.md format.")
    missing = [q["n"] for q in questions if q["n"] not in answers]
    if missing:
        sys.exit(f"Answer key has no answer for: {missing}")

    print(f"\nWeek {args.week} exam — {len(questions)} questions. Type A, B, C or D.\n")
    score, wrong = 0, []
    for q in questions:
        print(f"Q{q['n']}. {q['text']}")
        for letter, text in q["options"]:
            print(f"   {letter}) {text}")
        valid = {letter for letter, _ in q["options"]}
        a = ask("Your answer: ", valid)
        ok = a == answers[q["n"]]
        score += ok
        if not ok:
            wrong.append(q["n"])
        if args.review:
            print("  Correct!" if ok else f"  Wrong. Answer: {answers[q['n']]}")
            print(f"  {expl.get(q['n'], '')}")
        print()

    print("Now do the hands-on practical task in exam.md.")
    practical = "yes" if ask("Did you finish the practical task and pass its check? (Y/N): ",
                             {"Y", "N"}) == "Y" else "no"
    pct = save(args.week, score, len(questions), practical)

    print(f"\nScore: {score}/{len(questions)} ({pct}%) — "
          f"{'PASS' if pct >= PASS_MARK else 'NOT YET (pass mark is 70%)'}")
    if wrong:
        print("Review these questions:")
        for n in wrong:
            print(f"  Q{n}: answer {answers[n]} — {expl.get(n, '')}")
    print(f"Saved to {SCORES.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
