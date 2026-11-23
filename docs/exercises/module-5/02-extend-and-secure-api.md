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
2. Add `GET /schema/tables/{table_name}/summary` returning `table`, `columns`, `constraints`, `indexes`, and `truncated`.
3. Reuse the provider operations; retain route authentication, allowlist checks, bounded lists, and the safe 404 behavior. Do not accept SQL from a caller.
4. Write expected behavior, request a plan, and approve only the route/provider/test files needed.
5. Add regression tests for an allowed table, a non-allowlisted table, and a missing API key.
6. Run the full offline test suite and inspect the diff.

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
