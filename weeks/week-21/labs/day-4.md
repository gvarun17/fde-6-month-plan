# Week 21 · Day 4 (Thursday) — Build and push an image to GHCR

**Goal:** Publish your copilot API image from CI.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Add a job `image` that runs after `test` on the `main` branch:
   ```yaml
     image:
       needs: test
       if: github.ref == 'refs/heads/main'
       runs-on: ubuntu-latest
       permissions: {contents: read, packages: write}
       steps:
         - uses: actions/checkout@v4
         - uses: docker/login-action@v3
           with: {registry: ghcr.io, username: "${{ github.actor }}", password: "${{ secrets.GITHUB_TOKEN }}"}
         - uses: docker/build-push-action@v6
           with: {push: true, tags: "ghcr.io/${{ github.repository }}:${{ github.sha }}"}
   ```

2. Merge to main. Find the package on your GitHub profile → Packages.

3. Pull it locally: `docker pull ghcr.io/<you>/brightline-copilot:<sha>` and run it.

## Check that it works

```bash
docker pull ghcr.io/<you>/brightline-copilot:<sha> && docker run --rm -p 8100:8100 ghcr.io/<you>/brightline-copilot:<sha>
```

**Expected result:** The image pulls and the API starts (health endpoint answers).

**Done when:** Every merge to main publishes an image tagged with the commit SHA.

[← Back to week 21](../README.md)
