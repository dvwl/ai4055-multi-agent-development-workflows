---
layout: default
title: "Lab 1: Run the schema API"
permalink: /exercises/module-5/run-schema-api/
parent: "Module 5: Bridging the Database Context"
nav_order: 1
---

# Lab 1: Run the schema API

**Time:** 35 minutes · **Mode:** guided, then individual

## Objective

Run the shared FastAPI starter in fixture mode and trace API responses back to the provider.

If this is your first time using FastAPI, read the [FastAPI primer](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-4/fastapi-primer/) before setup. It explains the routes, `Depends`, provider injection, HTTP errors, and tests used below.

## Setup

Use the recommended fixture mode. **You do not need MySQL Server, Workbench, WSL, Docker, or database credentials.** From `demos/module-4-6-python/`, create the Python virtual environment and install the requirements as shown in the README, then create your local environment file:

```powershell
Copy-Item .env.example .env
```

Edit `.env` locally and replace `TOOL_API_KEY` with a throwaway value. Keep `SCHEMA_SOURCE=fixture`. The app loads `.env`; `.env.local` is not loaded by default. `.env` is ignored by Git—never commit it or paste its values into chat. In fixture mode no MySQL values are needed. If you cannot run the API on your company laptop, inspect `database_context/providers.py` (`FIXTURE`) and `schema.sql` as static references, and tell the instructor that the HTTP request portion could not be run.

**VS Code interpreter tip:** VS Code/Pylance may select your system Python (for example, Python 3.13) instead of this demo's virtual environment. If imports such as `fastapi.testclient` show `reportMissingImports`, run **Python: Select Interpreter** from the Command Palette and choose `demos\module-4-6-python\.venv\Scripts\python.exe`. In the integrated terminal, verify that environment with:

```powershell
.\.venv\Scripts\python.exe -c "from fastapi.testclient import TestClient; print('TestClient import OK')"
```

If the command succeeds but Pylance still reports the import, restart the Pylance language server. If it fails, install the demo requirements into this `.venv` as described in the README.

From the demo folder, run the tests and start the server:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m uvicorn database_context.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs`. The health route is unauthenticated liveness; schema routes are intended to require `X-API-Key`. Verify individual route behavior during the security stretch.

## Guided task

1. After setup, paste this prompt into Copilot Chat to guide the lab. It starts with the no-MySQL route and describes live MySQL as an optional branch. Do not paste keys or passwords into chat:

   ```text
   Help me complete the Module 5 API lab using `demos/module-4-6-python/README.md`. Start with the default `SCHEMA_SOURCE=fixture` path; assume I do not have MySQL unless I explicitly tell you otherwise. Guide me through creating `.env` from `.env.example`, keeping it local and using a throwaway `TOOL_API_KEY`, running the tests, and starting the API on `127.0.0.1:8000`. Then guide me through `/schema/tables`, columns and constraints for `orders`, and a non-allowlisted table. Explain that fixture metadata is an in-memory dictionary in `database_context/providers.py`, not persistent JSON/CSV/SQLite data, and compare its schema with `schema.sql`. If I explicitly confirm that an approved local MySQL server is available and I want the optional comparison, explain the separate `.env` settings and `SCHEMA_SOURCE=mysql` branch; never ask me to paste secrets, install MySQL, use a remote/production database, or claim live MySQL was tested when it was not. If MySQL is unavailable, stay in fixture mode and mark live verification as not performed.
   ```

2. Call `/schema/tables` using the API key.
3. Request columns and constraints for `orders`.
4. Follow the call from FastAPI route → provider → fixture data.
5. Compare the response to `schema.sql` and record any intentional differences.
6. Call a table not in the allowlist and record the status code and response.

## Independent task

Choose `products` or `order_items`. Predict the output before calling the route; then compare the actual JSON with the fixture and SQL schema. Explain each mismatch or truncation flag.

## Evidence

Capture the test result, one successful response, one safe rejection, and the source file that produced each result. Do not capture the API key in screenshots or logs.

![VS Code terminal output showing all six fixture-mode schema API tests passing, with coverage summarized and no key values shown.](../../assets/images/module-5/fixture-schema-api-tests.png)
