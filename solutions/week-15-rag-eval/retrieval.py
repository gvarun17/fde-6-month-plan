"""Chunk the Brightline knowledge base and evaluate keyword (BM25) retrieval.

Run:  pip install rank-bm25
      python retrieval.py
Vector search uses the same chunks; see week 14 and 15 labs.
"""
import json
import re
from pathlib import Path

from rank_bm25 import BM25Okapi

KB = Path.home() / "fde/repo/data/kb"
EVAL = Path.home() / "fde/repo/data/kb_eval.jsonl"


def chunk_markdown(path: Path, max_words: int = 60):
    """Split a Markdown file into chunks: one per bullet/paragraph group, max_words each."""
    title = path.read_text().splitlines()[0].lstrip("# ").strip()
    blocks = [b.strip() for b in re.split(r"\n(?=- |\| )|\n\n", path.read_text()) if b.strip()]
    chunks, cur = [], []
    for b in blocks:
        if b.startswith("#"):
            continue
        if sum(len(x.split()) for x in cur) + len(b.split()) > max_words and cur:
            chunks.append(" ".join(cur))
            cur = []
        cur.append(b)
    if cur:
        chunks.append(" ".join(cur))
    return [{"doc": path.name, "title": title, "text": f"{title}: {c}"} for c in chunks]


def tokenize(text: str):
    return re.findall(r"[a-z0-9$%]+", text.lower())


def load_chunks():
    out = []
    for p in sorted(KB.glob("*.md")):
        if p.name != "README.md":
            out += chunk_markdown(p)
    return out


def evaluate(search, k=3):
    rows = [json.loads(line) for line in EVAL.read_text().splitlines()]
    hits, rr = 0, 0.0
    for r in rows:
        docs = [c["doc"] for c in search(r["question"], k)]
        if r["doc"] in docs:
            hits += 1
            rr += 1 / (docs.index(r["doc"]) + 1)
    return {"questions": len(rows), f"hit_rate@{k}": round(hits / len(rows), 2), "mrr": round(rr / len(rows), 2)}


if __name__ == "__main__":
    chunks = load_chunks()
    bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])

    def bm25_search(q, k):
        scores = bm25.get_scores(tokenize(q))
        top = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)[:k]
        return [chunks[i] for i in top]

    print("chunks:", len(chunks))
    print("BM25:", evaluate(bm25_search, k=3))
