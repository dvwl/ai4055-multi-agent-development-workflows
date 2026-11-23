# Modules 4–6: Python database-context tool

This single starter is used progressively:

| Module | Use of the same project |
|---|---|
| 4 — Extensibility architecture | Trace the boundary and review the named tool contract. Do not build a webhook bridge. |
| 5 — Database context | Run the FastAPI service, inspect safe MySQL metadata operations, and implement/test a table-summary endpoint. |
| 6 — Hands-on lab | Add the summary operation to the MCP stdio server, connect it to Copilot, and verify the actual tool call. |

The default **fixture mode** runs offline with synthetic schema metadata. Optional MySQL mode reads metadata from a local training database. Both modes expose only a fixed allowlist of read-only schema operations; there is no arbitrary SQL endpoint.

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

Edit `.env` and replace `TOOL_API_KEY` with a local throwaway value. Keep `.env` untracked. For fixture mode, leave `SCHEMA_SOURCE=fixture`.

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

Fixture mode remains the default. MySQL Workbench is a client, not a database server; pair it with a locally installed MySQL Server or use it to connect to the Docker option below.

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
