# Week 08 · Day 3 (Wednesday) — Index in Chroma and search

**Goal:** Store chunk embeddings and run top-k search.

> 💲 **Cost warning:** Free with Ollama on your computer. Optional: Gemini API free tier (rate-limited; free-tier prompts may be used to improve Google products, so never send real customer data). Optional Bedrock steps cost money.

## Steps

1. `pip install chromadb`.

2. Create `index.py`:
   ```python
   import chromadb
   from chunker import load_chunks
   from llm import embed

   client = chromadb.PersistentClient(path="chroma_db")
   col = client.get_or_create_collection("brightline_kb", metadata={"hnsw:space": "cosine"})
   chunks = load_chunks()
   col.upsert(ids=[c["id"] for c in chunks],
              documents=[c["text"] for c in chunks],
              metadatas=[{"doc": c["doc"], "title": c["title"]} for c in chunks],
              embeddings=embed([c["text"] for c in chunks]))
   print(col.count())
   ```

3. Create `search.py` that embeds a question and calls `col.query(query_embeddings=[q], n_results=3)`. Print doc, distance and text.

4. Try: "Can I get Same Day delivery in Boston?" and "How long is the phone warranty?".

## Check that it works

```bash
python index.py && python search.py "How long is the phone warranty?"
```

**Expected result:** The chunk count, then `warranty.md` as the first result.

## Clean-up

- `rm -rf chroma_db` removes the local index (you can rebuild it any time).

**Done when:** Both test questions return the right document first.

[← Back to week 08](../README.md)
