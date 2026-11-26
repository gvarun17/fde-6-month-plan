# Week 22 · Day 2 (Tuesday) — Verify JWTs in FastAPI

**Goal:** Replace the API key with signed user tokens.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. `pip install pyjwt cryptography`. Generate an RSA key pair: `openssl genrsa -out priv.pem 2048 && openssl rsa -in priv.pem -pubout -out pub.pem`.

2. Write `issue_token.py` that signs a token with claims `sub` (customer ID, e.g. "572"), `iss`="https://idp.brightline.example", `aud`="copilot-api", `exp`=now+15 min, algorithm RS256.

3. In the copilot API, add a dependency `current_user()` that reads `Authorization: Bearer ...` and calls `jwt.decode(token, PUB, algorithms=["RS256"], audience="copilot-api", issuer=ISS)`. Return 401 on any error.

4. Use `sub` as the customer ID for `customer_orders` (the model never chooses it).

5. Test: a valid token, an expired token, a wrong audience, and a token signed with another key.

## Check that it works

```bash
pytest -q tests/test_auth.py
```

**Expected result:** 4 tests pass: valid → 200; expired, wrong audience, wrong key → 401.

**Done when:** The API trusts only verified tokens and uses `sub` for data access.

[← Back to week 22](../README.md)
