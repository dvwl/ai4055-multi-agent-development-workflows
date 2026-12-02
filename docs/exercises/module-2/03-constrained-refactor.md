---
layout: default
title: "Lab 3: Apply the rulebook to a Python service change"
permalink: /exercises/module-2/constrained-refactor/
parent: "Module 2: Rules and Constraints Engineering"
nav_order: 3
---

# Lab 3: Apply the rulebook to a Python service change

**Time:** 45 minutes · **Mode:** individual plan, optional implementation, peer review

## Task

Use `demos/module-4-6-python/` as the Python microservice example. Ask Copilot to plan `GET /schema/tables/{table_name}/summary`, composing the existing columns, constraints, and indexes operations. Preserve the API/provider boundary, API-key check, allowlist, response limits, and safe 404/503 behavior. Use fixture mode; MySQL is not required for the planning exercise.

This can remain plan-only. If the instructor approves implementation, use Python 3.11+ and the demo requirements from its README; do not enable MySQL just for this exercise.

1. Review the global and scoped rules from [Lab 2](write-test-instructions/).
2. Ask for a plan only by pasting:

   ```text
   Plan `GET /schema/tables/{table_name}/summary` in `demos/module-4-6-python/` by composing the existing columns, constraints, and indexes operations. Inspect `main.py`, `providers.py`, `test_api.py`, and the scoped instructions. Preserve the API/provider boundary, API-key check, allowlist, response limits, and safe 404/503 behavior. Use fixture mode; do not add arbitrary SQL, expose records, or edit files. Return the exact files, response/error contract, tests for success, missing key, unknown table, and unavailable provider, plus any assumptions. Stop at the plan.
   ```

   Require file paths, the current response/error contract, and tests for success, missing key, unknown table, and unavailable provider; do not allow edits yet.
3. Compare the plan with `main.py`, `providers.py`, and `test_api.py`. Mark unsupported routes, schema fields, and assumptions.
4. Approve a bounded change only if its acceptance criteria are clear. Use a disposable branch and fixture mode if implementing.
5. Review the diff and tests yourself; check for arbitrary SQL, new dependencies, or unrelated edits.
6. Ask a peer to mark each convention as evidenced, missing, or not applicable.

## Stop conditions

Stop and ask for clarification if a generated rule conflicts with the existing API contract, if the request implies unapproved data exposure, or if Copilot invents a route or schema field.

## Success evidence

An evidence-backed plan, a convention-to-file map, a focused diff and test output if implementation was approved, plus one example of a rule that helped—or failed to help—constrain the change.
