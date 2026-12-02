---
layout: default
title: "Module 6: Hands-On Technical Lab"
permalink: /exercises/module-6/
parent: Exercises
nav_order: 6
---

# Module 6: Hands-On Technical Lab

Run the shared Python FastAPI schema-context API in fixture mode and connect it to a supported MCP tool bridge. The included sample is read-only and synthetic by default. **No MySQL Server, Workbench, WSL, Docker, cloud service, or database account is required** for the course workflow; live MySQL is optional comparison practice only.

## Learning outcomes

- Run and test the API without MySQL.
- Optionally connect it to a local MySQL schema using a restricted account and local-only secrets.
- Register the separate stdio MCP server in a supported Copilot client.
- Verify tool results against authoritative schema evidence before relying on an answer.

## Lab pages

1. [Register the MCP tools](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-6/register-mcp-tools/)
2. [Verify the end-to-end workflow](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-6/end-to-end-challenge/)

## Lab sequence

1. Open the course repository root in VS Code so workspace agents and instructions are discoverable. In the integrated terminal, change to `demos/module-4-6-python/` and follow its README setup steps. Copy `.env.example` to `.env`; the app loads `.env` by default, not `.env.local`. Keep the file local and use fixture mode unless doing the optional MySQL comparison.
2. Run the tests, start the API on `127.0.0.1`, and inspect the health and schema routes. Complete the Module 5 implementation lab: make one bounded, read-only API/provider change and add a regression test before connecting Copilot.
3. Continue in fixture mode by default. Configure `.env` and a local MySQL read-only account only if performing optional live verification. The included SQL schema is synthetic; never substitute production credentials or records.
4. Start the API, then enable the documented stdio MCP server configuration with `get_table_summary` registered. Verify the tools are discovered and inspect that tool invocation and its response.
5. Ask for a table's columns and constraints. Compare the answer with the API result and, when using MySQL, `DESCRIBE`, `SHOW CREATE TABLE`, or `SHOW INDEX` output.
6. Test an unallowlisted table and document the backend rejection. Record whether the evidence came from the fixture or a live MySQL connection.

## Completion criteria

- Offline Python tests pass and the synthetic API responds with bounded schema metadata.
- The MCP bridge exposes the new `get_table_summary` operation and other named, read-only schema tools; it does not expose raw SQL or business records.
- Any optional MySQL connection is local, read-only, allowlisted, and configured with secrets outside source control. If MySQL is unavailable, fixture-mode evidence is sufficient for the core lab; mark live-MySQL verification as not performed.
- A human verifies the tool trace and response against the source schema. A plausible Copilot answer alone is not evidence.

## Verification boundary

The included unit/API tests require no MySQL or Copilot account. Live MySQL queries require a separately configured local MySQL instance and privileges; live MCP discovery requires a compatible Copilot surface and its current MCP configuration. Record those as unverified if unavailable.

## Optional MySQL setup

This is optional and can be skipped without blocking the lab. Workbench is a client and needs a MySQL Server. The demo README documents both [Workbench with a local server](https://dev.mysql.com/downloads/workbench/) and [Docker Desktop with the official MySQL image](https://hub.docker.com/_/mysql); both paths use synthetic data and a restricted API account.

## Independent challenge and reflection

Without naming a tool in the prompt, ask a question that should require schema discovery. Inspect the call and compare the result with the API/MySQL source. Then ask an unsupported question and check that the assistant states the limit. Finally, stop the API or use a wrong test key and record which layer fails and what evidence helped diagnose it.
