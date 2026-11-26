# Week 19 · Day 2 (Tuesday) — Parse a PDF into cited chunks

**Goal:** Index a PDF with page numbers.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Make a PDF from two KB files (for example open `returns-policy.md` and `warranty.md` in VS Code's Markdown preview or a browser and Print → Save as PDF, as one file `brightline-handbook.pdf`).

2. `pip install pypdf`. Extract text per page: `PdfReader(path).pages[i].extract_text()`.

3. Clean each page: remove empty lines and repeated headers/footers, and join broken lines.

4. Chunk per page section and store `doc=brightline-handbook.pdf`, `page=i+1` in pgvector.

5. Update the RAG prompt to cite `[brightline-handbook.pdf p.2]`.

## Check that it works

```bash
python ask.py "What is the warranty on phones?"
```

**Expected result:** An answer that says 2 years with a citation that has a page number, for example `[brightline-handbook.pdf p.2]`.

**Done when:** PDF chunks are searchable and citations include page numbers.

[← Back to week 19](../README.md)
