---
layout: default
title: "Lab 2: Verify the end-to-end workflow"
permalink: /exercises/module-6/end-to-end-challenge/
parent: "Module 6: Hands-On Technical Lab"
nav_order: 2
---

# Lab 2: Verify the end-to-end workflow

**Time:** 55 minutes · **Mode:** independent challenge, peer demonstration

## Challenge

Finish the Module 5 code change by exposing `GET /schema/tables/{table_name}/summary` as the named MCP tool `get_table_summary`. Demonstrate that the answer depends on a live tool result rather than model recall.

From `demos/module-4-6-python/`, run the API tests in the VS Code integrated terminal:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

If the API is not already running, start it in a separate terminal and leave it running during the MCP check:

```powershell
.\.venv\Scripts\python.exe -m uvicorn database_context.main:app --host 127.0.0.1 --port 8000
```

1. Confirm the test command above passed, then verify the summary route handles an allowed and non-allowlisted table.
2. Ask a natural-language schema question without naming the tool. Paste this prompt into Copilot Chat and check the actual invocation:

   ```text
   Verify the end-to-end `get_table_summary` workflow from Copilot through the MCP server to the local schema API. From `demos/module-4-6-python/`, run `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` in the VS Code integrated terminal and show the actual output. If the API is not already running, ask me to start it in a separate terminal with `.\.venv\Scripts\python.exe -m uvicorn database_context.main:app --host 127.0.0.1 --port 8000`; do not claim it is running unless startup output confirms it. Verify the summary route for an allowed and non-allowlisted table. Then ask a natural-language schema question and inspect the actual tool invocation and structured result against `schema.sql`. Confirm that customer/order records are not exposed. With my approval, stop and restart the local API to identify the failing layer and verify recovery. Do not add arbitrary SQL or expose credentials. Report three prompt/result pairs and clearly separate fixture evidence from anything not verified with MySQL.
   ```
3. Inspect the `get_table_summary` invocation and structured response.
4. Compare columns, constraints, and indexes with `schema.sql` in fixture mode or MySQL Workbench in live mode.
5. Ask for customer/order records; verify the assistant reports that this schema-only tool does not expose business data.
6. Stop the API, repeat a request, and locate the failing layer. Restart the API and verify recovery.

7. Select **security-auditor** in the **Agent dropdown** and paste this review request:

   ```text
   Review `demos/module-4-6-python/database_context/main.py` and `database_context/mcp_server.py` for authentication and trust-boundary issues in the schema-summary request path. Trace how a Copilot tool call reaches the local API, cite file/line evidence for any actionable finding, and state what you could not verify. Do not edit files, run commands, or claim the service is secure.
   ```

   Verify any finding against the actual MCP call and API behavior. Select a general-purpose agent again before making any changes.

## Optional extension

Add one additional **read-only schema** operation. Restrict it to allowlisted tables, bound the result, test unknown-table handling, and explicitly register only the required tool. Do not add generic SQL execution.

## Peer scorecard

| Criterion | Evidence |
|---|---|
| Tool was actually invoked | Expanded call visible in Copilot activity |
| Response is grounded | Compared to API/fixture/MySQL evidence |
| Unknown input is safe | Backend rejection without SQL leakage |
| Failure is diagnosable | Correct layer identified from evidence |
| Scope is controlled | No exposed credentials or extra tool permissions |

## Deliverable

Three prompt/result pairs, scorecard, and a brief note on what remains unverified when using fixture mode instead of MySQL.
