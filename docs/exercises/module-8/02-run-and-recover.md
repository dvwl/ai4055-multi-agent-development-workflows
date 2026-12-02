---
layout: default
title: "Lab 2: Run the workflow and recover"
permalink: /exercises/module-8/run-and-recover/
parent: "Module 8: Multi-File Workflow Orchestration"
nav_order: 2
---

# Lab 2: Run the workflow and recover

**Time:** 45 minutes · **Mode:** individual, then pair review

## Steps

1. Use `.github/prompts/08-refactor-plan.prompt.md` to produce the plan. Inspect cited files and approve scope. Paste this instruction when starting the staged workflow:

   ```text
   Use `.github/prompts/08-refactor-plan.prompt.md` to plan the Module 1 `find_tickets` refactor. Inspect the cited files and ask me to approve the scope. Only after approval, use `.github/prompts/08-implement-approved-plan.prompt.md` and implement the contract, behavior, and tests in dependency order, pausing after each stage for diff review. From `demos/module-1-python/`, run `python -m compileall customer_ops tests` and `python -m unittest discover -s tests -v`. If a check fails, classify it as regression, pre-existing, or environment-related; fix only an approved in-scope cause. Finish with `.github/prompts/08-verify-and-report.prompt.md` and compare its claims with the actual diff and output. Do not have multiple agents edit shared files concurrently.
   ```
2. Use `.github/prompts/08-implement-approved-plan.prompt.md` only after an explicit human approval.
3. Implement the contract before the behavior and tests. Update dependent imports/callers in dependency order and pause after each stage to inspect the diff.
4. From `demos/module-1-python/`, run Python's syntax compilation check and the full unit suite:

   ```powershell
   python -m compileall customer_ops tests
   python -m unittest discover -s tests -v
   ```

   `compileall` checks syntax/bytecode; the unit tests exercise imports and behavior. Neither replaces review of the full diff.
5. If a test fails, classify it as a regression, pre-existing issue, or environment failure. Fix only an in-scope root cause; otherwise stop and report.
6. Use `.github/prompts/08-verify-and-report.prompt.md` for a read-only final review. Compare its report with the actual diff and test output.

## Parallel-work decision

Select a task adjacent to the refactor (such as independent documentation review). Decide whether it can run in parallel without editing shared files. Record synchronization and integration checks. Do not have multiple agents edit the same service or test files concurrently.

## Deliverable

Approved plan, staged diff, test results, recovery classification (if a failure occurred), and a final evidence-based report. Note whether any described workflow stage was manually invoked rather than automated.
