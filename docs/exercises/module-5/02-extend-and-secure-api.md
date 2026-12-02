---
layout: default
title: "Lab 2: Extend and secure the API"
permalink: /exercises/module-5/extend-secure-api/
parent: "Module 5: Bridging the Database Context"
nav_order: 2
---

# Lab 2: Extend and secure the API

**Time:** 55 minutes · **Mode:** guided implementation, peer review

## Objective

Implement a bounded schema-summary operation using the existing FastAPI/provider boundaries.

## Task

1. Inspect `database_context/main.py`, `providers.py`, and the API tests.
2. Define the response contract for `GET /schema/tables/{table_name}/summary`: `table`, `columns`, `constraints`, `indexes`, and `truncated`.
3. Reuse the provider operations; retain route authentication, allowlist checks, bounded lists, and the safe 404 behavior. Do not accept SQL from a caller.
4. Ask Copilot to implement the summary route by pasting this prompt. Review the plan before approving any edits:

   ```text
   Inspect `database_context/main.py`, `providers.py`, and the API tests in `demos/module-4-6-python/`. Plan and implement `GET /schema/tables/{table_name}/summary` returning `table`, `columns`, `constraints`, `indexes`, and `truncated`. Reuse existing provider operations and preserve route authentication, the table allowlist, bounded lists, safe 404 behavior, and the API/provider boundary. Do not accept caller-supplied SQL or connect to MySQL. Show the files and tests in a plan first; wait for my approval, then make the smallest change, add tests for allowed/unknown tables and missing API key, and run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` from `demos/module-4-6-python/` in the VS Code integrated terminal. Show the actual terminal output and report the exact command/result; do not claim success if it was not run.
   ```

5. Add regression tests for an allowed table, a non-allowlisted table, and a missing API key.
6. Run the full offline test suite and inspect the diff. From `demos/module-4-6-python/`, use:

   ```powershell
   .\.venv\Scripts\python.exe -m unittest discover -s tests -v
   ```

## Dedicated lab stretch: security bug fix

Continue this challenge during the dedicated learner lab, after the core API walkthrough. The separate `demos/module-4-6-python/bug-lab/` contains an expected-failing security regression test. It is intentionally kept outside the normal baseline test suite so the starter tests stay green. Investigate the failing behavior before making a change.

1. From `demos/module-4-6-python/`, run the expected-failing test:

   ```powershell
   .\.venv\Scripts\python.exe -m unittest discover -s bug-lab -v
   ```

2. Select **security-auditor** from the Copilot Chat **Agent dropdown**. Do not type `/security-auditor`; paste this as the chat message:

   ```text
   Review only `database_context/main.py`, `tests/test_api.py`, and `bug-lab/test_missing_ddl_auth.py` for the security defect exercised by the bug-lab test. Explain the exact route and missing control, cite file/line evidence, state the condition and impact, and recommend the smallest fix. Do not edit files or run commands. Do not report unrelated speculative findings.
   ```

3. Verify the finding against the route and failing assertion yourself. Then switch the **Agent dropdown** to **python-implementer** and paste:

   ```text
   Fix the confirmed missing API-key check on `GET /schema/tables/{table_name}/ddl` in `database_context/main.py`. Add a permanent regression test to `tests/test_api.py` proving the route rejects a request without `X-API-Key` and accepts the valid test key. Do not change provider behavior or any other endpoint. Show the planned files first and wait for approval. After approval, from `demos/module-4-6-python/`, run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` and `.\.venv\Scripts\python.exe -m unittest discover -s bug-lab -v` in the VS Code integrated terminal. Show both actual terminal outputs, then report the exact results and diff.
   ```

4. Inspect the diff, confirm the DDL route has the same authentication dependency as the other schema routes, and verify both test commands pass. Do not use real credentials or a remote database.

## Optional MySQL practice

With instructor approval, load `schema.sql` into a disposable local MySQL instance. Create a least-privilege reader, populate `.env`, set `SCHEMA_SOURCE=mysql`, and repeat the request. Compare against `SHOW CREATE TABLE` or `SHOW INDEX`. Skip this if local MySQL is unavailable; do not use a remote production database.

## Peer review checklist

- Does an unknown table fail before a metadata query for that table?
- Is SQL input from the model completely absent?
- Are errors safe for callers while diagnostic details stay in logs?
- Is the API bound to `127.0.0.1` for this lab?
- Does the test prove behavior rather than only assert a constant?

## Deliverable

The summary route, regression tests, exact test output, and a short threat-model note. Module 6 will expose this route as the `get_table_summary` MCP tool.
