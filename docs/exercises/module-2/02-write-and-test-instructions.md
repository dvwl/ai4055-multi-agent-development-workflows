---
layout: default
title: "Lab 2: Write and test instructions"
permalink: /exercises/module-2/write-test-instructions/
parent: "Module 2: Rules and Constraints Engineering"
nav_order: 2
---

# Lab 2: Write and test instructions

**Time:** 35 minutes · **Mode:** individual, then peer review

## Goal

Generate and review a repository-tailored instruction rulebook for the Python FastAPI schema service, then test global and path-specific guidance.

The source-inspection and planning steps need no service startup. If you run the API tests, use Python 3.11+ and the documented requirements; fixture mode does not require MySQL.

## Task

1. Inspect `demos/module-4-6-python/database_context/main.py`, `providers.py`, and `tests/test_api.py`. Record existing API, provider, error, and test conventions.
2. On a disposable branch, open **Chat: Open Customizations → Instructions** or edit `.github/copilot-instructions.md` directly. Ask Copilot to suggest a scoped draft by pasting:

   ```text
   Inspect `demos/module-4-6-python/database_context/main.py`, `providers.py`, and `tests/test_api.py`, plus the current `.github` instructions. Propose a concise global rulebook and scoped `.instructions.md` rules for the API boundary, provider/data access, and tests. Include appropriate `applyTo` patterns and a concrete matching and non-matching file to verify each. Preserve valid existing guidance. Show the full proposed files and wait for my approval before editing. Do not claim prompt rules enforce permissions.
   ```

   Compare every rule with the source and preserve valid existing guidance.
3. Add scoped `.instructions.md` rules with `applyTo` patterns for the API boundary, provider/data access, and tests.
4. Check each pattern against a matching file and a non-matching file such as a course Markdown page. The sample has no UI folder.
5. Start a fresh chat and ask Copilot to plan a bounded API change without editing. Check whether the plan follows route/provider/error/test conventions.
6. Ask a peer to find vague, overlapping, over-broad, stale, or unenforceable rules. Revise the draft and record the evidence.

If the Agent Customizations editor is unavailable in the VS Code build used for class, create or edit the supported instruction file directly. Do not present prompt instructions as an access-control guarantee.

## Challenge

Create an intentionally ambiguous rule such as “make the API robust.” Ask two learners to interpret it independently, then replace it with observable route, provider, error, and test criteria.

## Deliverable

Submit the reviewed global rules, scoped `applyTo` files, match/non-match evidence, a short plan response, peer feedback, and the revised rulebook. Do not leave experimental rules in the shared branch unless the instructor approves them.
