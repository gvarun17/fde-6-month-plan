# Week 05 · Day 3 (Wednesday) — Test the API · Install Docker and run your first containers

**Goal:** Part A: Cover the happy and error paths with pytest and TestClient. Part B: Install Docker and learn the core commands.

> 💲 **Cost warning:** Docker Desktop is free for personal use, education and small businesses (fewer than 250 employees and less than $10 million revenue). Larger companies need a paid plan. On Linux/WSL you can also install Docker Engine for free.

## Steps

1. **[Part A — Test the API]** Create `tests/test_api.py` with tests for: health, 401 without key, order 42 (customer 496, total 85.2), 404, 422 for a bad ticket, and 13 orders for customer 572.

2. Run `DB_PATH=~/fde/repo/data/shop.db pytest -q`.

3. Add the project to Git with a README (how to run, endpoints, example curl).

4. Push to GitHub as `orders-api`.

5. **[Part B — Install Docker and run your first containers]** **Windows:** install Docker Desktop and turn on the WSL 2 backend. **macOS:** install Docker Desktop. **Ubuntu:** follow https://docs.docker.com/engine/install/ubuntu/.

6. Run `docker run hello-world`.

7. Run a container in the background: `docker run -d --name web -p 8080:80 nginx`. Open http://localhost:8080.

8. Inspect: `docker ps`, `docker logs web`, `docker exec -it web sh` (type `exit` to leave).

9. Stop and remove: `docker stop web && docker rm web`. List images: `docker images`.

## Check that it works

```bash
# Part A
pytest -q
# Part B
docker run --rm hello-world | head -2
```

**Expected result:** Part A: `6 passed`. Part B: `Hello from Docker!`

## Clean-up

- `docker rm -f web` if it still runs. `docker image prune` removes unused images.

**Done when:** Part A: Six tests pass and the repo is on GitHub. Part B: You ran, inspected, stopped and removed a container.

[← Back to week 05](../README.md)
