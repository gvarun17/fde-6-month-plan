# Week 19 · Day 1 (Monday) — pgvector in Docker

**Goal:** Move your chunk index into PostgreSQL.

> 💲 **Cost warning:** Free with Ollama and local tools. Optional hosted-model steps (Gemini free tier, Bedrock) are marked; never send real customer data to a free tier.

## Steps

1. Start PostgreSQL with pgvector:
   ```bash
   docker run -d --name pgv -e POSTGRES_USER=app -e POSTGRES_PASSWORD=app -e POSTGRES_DB=kb \
     -p 5433:5432 -v pgvdata:/var/lib/postgresql/data pgvector/pgvector:pg16
   ```

2. `pip install "psycopg[binary]" pgvector`. Create the table:
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   CREATE TABLE chunks (
     id text PRIMARY KEY, doc text, page int, section text, audience text DEFAULT 'public',
     content text, content_hash text, embed_model text, embedding vector(768));
   ```
   (768 is the size of `nomic-embed-text` vectors; change it if your model differs.)

3. Write `index_pg.py`: chunk the KB, embed with `llm.embed`, and upsert with `register_vector(conn)` and `INSERT ... ON CONFLICT (id) DO UPDATE`.

4. Search: `SELECT doc, content, embedding <=> %s AS dist FROM chunks ORDER BY dist LIMIT 3`.

5. Add an HNSW index: `CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);`.

## Check that it works

```bash
docker exec pgv psql -U app -d kb -tAc "SELECT COUNT(*), COUNT(DISTINCT doc) FROM chunks;"
```

**Expected result:** About 18 chunks from 8 documents (for example `18|8`).

## Clean-up

- Keep it for this week. Afterwards: `docker rm -f pgv && docker volume rm pgvdata`.

**Done when:** Retrieval from pgvector passes your week 9 retrieval eval (hit rate@3 ≥ 0.9).

[← Back to week 19](../README.md)
