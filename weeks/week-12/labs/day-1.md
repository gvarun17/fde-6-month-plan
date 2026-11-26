# Week 12 · Day 1 (Monday) — Settings, structure and Makefile

**Goal:** Create the Capstone 2 repository skeleton with typed settings.

> ✅ **Cost:** Free. This lab uses only free tools on your computer.

## Steps

1. Create a new repo `brightline-integration` with the layout from the study content. Copy in your API (week 9–10) and pipeline (week 11).

2. `pip install pydantic-settings`. Create `app/settings.py`:
   ```python
   from pydantic_settings import BaseSettings, SettingsConfigDict

   class Settings(BaseSettings):
       model_config = SettingsConfigDict(env_file=".env", extra="ignore")
       database_url: str
       api_key: str
       webhook_secret: str
       log_level: str = "INFO"

   settings = Settings()
   ```

3. Create `.env.example` with fake values and copy it to `.env`. Check that `.env` is in `.gitignore`.

4. Create a `Makefile` with `up`, `down`, `load`, `test`, `lint`, `logs` targets.

## Check that it works

```bash
make lint && python -c "from app.settings import settings; print(settings.log_level)"
```

**Expected result:** Lint passes and `INFO` is printed. Removing `API_KEY` from `.env` makes the import fail with a clear validation error.

**Done when:** The skeleton exists, settings are validated, and `make` targets work.

[← Back to week 12](../README.md)
