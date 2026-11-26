# Week 17 · Day 1 (Monday) — Lambda container image with Mangum

**Goal:** Run the copilot API as a Lambda container locally, then push it to ECR.

> 💲 **Cost warning:** ECR storage is about $0.10 per GB-month; one image costs a few cents per month. Delete old images.

## Steps

1. `pip install mangum`. In `api/main.py` add `from mangum import Mangum` and `handler = Mangum(app)`.

2. Create `Dockerfile.lambda`:
   ```dockerfile
   FROM public.ecr.aws/lambda/python:3.12
   COPY requirements-lambda.txt .
   RUN pip install --no-cache-dir -r requirements-lambda.txt
   COPY copilot ./copilot
   COPY api ./api
   CMD ["api.main.handler"]
   ```
   `requirements-lambda.txt` holds only runtime packages (fastapi, mangum, boto3, numpy, pydantic, pyjwt, openai if you use Gemini).

3. Build and test locally with the built-in emulator: `docker build -f Dockerfile.lambda -t copilot-lambda .` then `docker run -p 9000:8080 copilot-lambda` and POST an API Gateway v2 test event to `http://localhost:9000/2015-03-31/functions/function/invocations`.

4. Create an ECR repository (Terraform or `aws ecr create-repository --repository-name brightline-copilot`), log in, tag and push.

## Check that it works

```bash
aws ecr describe-images --repository-name brightline-copilot --query 'imageDetails[].imageTags' --output text
```

**Expected result:** Your image tag (for example the commit SHA).

## Clean-up

- Old images: add an ECR lifecycle policy that keeps the last 3 images.

**Done when:** The image runs in the local Lambda emulator and is in ECR.

[← Back to week 17](../README.md)
