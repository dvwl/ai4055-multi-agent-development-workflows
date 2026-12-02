# Modules 4–6: Python database-context tool

This single starter is used progressively:

| Module | Use of the same project |
|---|---|
| 4 — Extensibility architecture | Trace the boundary and review the named tool contract. Do not build a webhook bridge. |
| 5 — Database context | Run the FastAPI service, inspect safe MySQL metadata operations, and implement/test a table-summary endpoint. |
| 6 — Hands-on lab | Add the summary operation to the MCP stdio server, connect it to Copilot, and verify the actual tool call. |

Learners who are new to FastAPI can use the [course-site FastAPI primer](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-4/fastapi-primer/) before the Module 5 API walkthrough. It traces a real route, its dependencies, provider, errors, and test.

The recommended course path is **fixture mode**: it runs offline with synthetic schema metadata and needs no MySQL Server, MySQL Workbench, WSL, Docker, or database account. The API returns the fixture data through the same routes used by the labs. Optional MySQL mode is only for learners who want to compare those results with a live local server. Both modes expose only a fixed allowlist of read-only schema operations; there is no arbitrary SQL endpoint.

The synthetic fixture is an in-memory Python dictionary defined in `database_context/providers.py` (`FIXTURE`); it does not read or write JSON, CSV, or SQLite files. Its reference DDL is in `schema.sql`. Learners can inspect those files directly if they cannot start a local API; however, a running fixture-mode API is needed to exercise the HTTP and MCP request paths.

This starter returns **schema metadata only**. It does not query customer/order records or provide the telemetry endpoint described in the original capstone outline. The capstone's account records are separate in-memory synthetic fixtures.

## Prerequisites

- Python 3.11 or later.
- VS Code with a Copilot surface that supports MCP for the end-to-end exercise.
- Optional: local MySQL 8+ and MySQL Workbench for live metadata validation.

## Install and run the offline starter

From this directory, create a local environment and install the requirements:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and replace `TOOL_API_KEY` with a local throwaway value. Keep `.env` untracked; `.gitignore` excludes it. The app uses `python-dotenv`'s default `load_dotenv()` behavior, which loads `.env` from the working directory/parent directories. It does not automatically load `.env.local`, so use the documented `.env` filename. For fixture mode, leave `SCHEMA_SOURCE=fixture` (the default). No MySQL connection settings are needed.

In VS Code, select this demo's `.venv\Scripts\python.exe` using **Python: Select Interpreter**. Pylance may otherwise use system Python and report `fastapi.testclient` unresolved. Verify the import with the command in the Module 5 lab; if it succeeds but the warning remains, restart the Pylance language server.

Run the tests:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Start the API on loopback only:

```powershell
.\.venv\Scripts\python.exe -m uvicorn database_context.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs` and try `GET /health`, then use an `X-API-Key` header for the schema routes. The service binds to loopback; do not expose it through a tunnel or public interface during this lab.

## Optional live MySQL mode

Skip this entire section if MySQL is unavailable or blocked by company-device policy. The fixture-mode API and exercises still work without it; record live-MySQL verification as not performed. MySQL Workbench is only a client, not a database server; a live comparison also requires a locally installed MySQL Server or the Docker option below.

### Workbench with a locally installed MySQL Server

- Install [MySQL Workbench](https://dev.mysql.com/downloads/workbench/) and consult the [Workbench installation guide](https://dev.mysql.com/doc/workbench/en/wb-installing.html).
- Install and start a local MySQL Server separately using the [MySQL Installer for Windows](https://dev.mysql.com/downloads/installer/) or your platform's official MySQL package.
- Use Workbench to run `schema.sql` against a disposable local server. The script creates only synthetic `training_company` tables.

### Docker Desktop with the official MySQL image

- Install [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) and review the [official MySQL image](https://hub.docker.com/_/mysql) and [Compose documentation](https://docs.docker.com/compose/).
- From this directory, copy `.env.example` to `.env`. Set `MYSQL_ROOT_PASSWORD` to a throwaway local value; keep the file untracked.
- Start the local server. `compose.yaml` binds only to `127.0.0.1`, creates `training_company`, and runs `schema.sql` when initializing a new data volume:

  ```powershell
  docker compose up -d mysql
  ```

- Connect Workbench to `127.0.0.1` on the configured `MYSQL_PORT` (default `3306`) as `root`, using the local root password. If port `3306` is already occupied, set `MYSQL_PORT=3307` in `.env`; the API uses the same port setting.
- Create the API's restricted account in Workbench, then set matching `MYSQL_USER` and `MYSQL_PASSWORD` values in `.env`:

  ```sql
  CREATE USER 'schema_reader'@'%' IDENTIFIED BY 'replace-with-a-local-password';
  GRANT SELECT, SHOW VIEW ON training_company.* TO 'schema_reader'@'%';
  ```

The image is deliberately not given `MYSQL_USER`/`MYSQL_PASSWORD`, which would initialize a broader application account. The `schema.sql` initialization runs only for a new volume. Stop with `docker compose down`; remove the disposable training volume only when you intentionally want to reset its data.

### Connect the API

For either setup, set `SCHEMA_SOURCE=mysql`, `MYSQL_HOST=127.0.0.1`, and the matching port, database, and read-only account in `.env`. Restrict `SCHEMA_ALLOWLIST` to the tables learners may inspect, restart the API, and compare results with Workbench. Never use production credentials or customer data.

Never use production credentials or customer data. The API's local API key is a lab boundary, not a production identity/tenant authorization system.

## Module 6: configure the MCP bridge

The MCP process is a separate stdio server. It calls the local API; it does not connect directly to MySQL. Review `copilot-mcp-config.example.json` and adapt it for your local paths. It is an example for the **user-level Copilot `mcp-config.json`** (or the VS Code Copilot MCP configuration editor), where a working directory can be set. A workspace-root `.mcp.json` is an alternative with different field support; check the current reference before using it. Do not use the deprecated `.vscode/mcp.json` format for a new Copilot-harness setup.

Set `CONTEXT_API_KEY` in the environment of the process that launches the MCP server, with the same throwaway value as `TOOL_API_KEY`. The example uses an environment-variable reference; it does not contain the key. Restart VS Code after changing its parent environment if needed.

The baseline MCP server provides `list_schema_tables`, `get_table_columns`, `get_table_constraints`, `get_table_indexes`, and `get_table_ddl`. Module 6 extends it with `get_table_summary`, which calls the new summary route from Module 5. Select only the tools needed. Inspect startup requests and tool activity; verify an answer against the API fixture or local MySQL metadata.

## Security and failure checks

- Missing/wrong API key: request is rejected.
- Unknown or non-allowlisted table: safe not-found response.
- Excess metadata: response is capped and reports truncation.
- Database unavailable or configuration invalid: safe service error; logs retain diagnostic detail.
- Caller-supplied SQL is never accepted. Values use driver parameters; table identifiers are allowlisted and quoted only after validation.

## Test limits

The unit/API suite uses fixture mode and does not require MySQL or a Copilot account. It does not prove live MySQL privileges, OS secret handling, MCP discovery in every Copilot surface, or production authorization. Record those checks separately when unavailable.

## Optional instructor-led bug-fix stretch

The `bug-lab/` folder contains a separate expected-failing security regression test for the Modules 4–6 exercise. The regular starter suite is unchanged. Use the `security-auditor` agent to locate the issue, then the `python-implementer` agent to make a reviewed fix and add a regression test. Keep the service on loopback and use fixture data only.
