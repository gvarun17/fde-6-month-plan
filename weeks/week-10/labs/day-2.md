# Week 10 · Day 2 (Tuesday) — PostgreSQL in a container with a volume

**Goal:** Run a database whose data survives container restarts.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Start Postgres:
   ```bash
   docker volume create pgdata
   docker run -d --name pg -e POSTGRES_USER=app -e POSTGRES_PASSWORD=app -e POSTGRES_DB=shop \
     -p 5432:5432 -v pgdata:/var/lib/postgresql/data postgres:16
   ```

2. Connect: `docker exec -it pg psql -U app -d shop`. Run `\l`, `\dt`, `SELECT version();`.

3. Create a table and insert a row: `CREATE TABLE notes (id serial PRIMARY KEY, body text); INSERT INTO notes (body) VALUES ('hello');`

4. Remove the container (`docker rm -f pg`) and start it again with the same command. The row is still there because of the volume.

## Check that it works

```bash
docker exec pg psql -U app -d shop -tAc "SELECT body FROM notes;"
```

**Expected result:** `hello` (after the container was removed and started again).

## Clean-up

- `docker rm -f pg` and `docker volume rm pgdata` when you finish this lab.

**Done when:** Data survived a container restart.

[← Back to week 10](../README.md)
