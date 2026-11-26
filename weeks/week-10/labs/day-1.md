# Week 10 · Day 1 (Monday) — Install Docker and run your first containers

**Goal:** Install Docker and learn the core commands.

> 💲 **Cost warning:** Docker Desktop is free for personal use, education and small businesses (fewer than 250 employees and less than $10 million revenue). Larger companies need a paid plan. On Linux/WSL you can also install Docker Engine for free.

## Steps

1. **Windows:** install Docker Desktop and turn on the WSL 2 backend. **macOS:** install Docker Desktop. **Ubuntu:** follow https://docs.docker.com/engine/install/ubuntu/.

2. Run `docker run hello-world`.

3. Run a container in the background: `docker run -d --name web -p 8080:80 nginx`. Open http://localhost:8080.

4. Inspect: `docker ps`, `docker logs web`, `docker exec -it web sh` (type `exit` to leave).

5. Stop and remove: `docker stop web && docker rm web`. List images: `docker images`.

## Check that it works

```bash
docker run --rm hello-world | head -2
```

**Expected result:** `Hello from Docker!`

## Clean-up

- `docker rm -f web` if it still runs. `docker image prune` removes unused images.

**Done when:** You ran, inspected, stopped and removed a container.

[← Back to week 10](../README.md)
