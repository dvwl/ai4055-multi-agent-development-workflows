---
layout: default
title: "Lab 3: Add quality gates"
permalink: /exercises/module-7/quality-gates/
parent: "Module 7: Governance, Licensing, and Resource Allocations"
nav_order: 3
---

# Lab 3: Add quality gates

**Time:** 35 minutes · **Mode:** guided demonstration and individual verification

## Safety note

Use a disposable branch or copy. The sample hooks download third-party code when installed. Review the repository, pinned revision, and hook behavior before installation. Do not install or run hooks on a production workstation without approval.

## Steps

1. Inspect `demos/module-7-governance/pre-commit-config.yaml`. Ask Copilot to review the hooks by pasting:

   ```text
   Review `demos/module-7-governance/pre-commit-config.yaml`. For each hook, explain the defect it catches and what it cannot prove, including the local Module 1 test hook's scope. Before installing or running third-party hooks, show me the pinned revisions and behavior and wait for instructor approval. If approved, guide me through a disposable copy, capture a successful run and a deliberately failing test/format case, then explain why local hooks can be skipped and how required CI/branch protection adds team enforcement. Do not change production files or claim tests prove security.
   ```
2. If approved, install `pre-commit` and use the sample configuration in a disposable clone/copy of this course repo; its local test-runner path assumes the repository layout.
3. Run `pre-commit run --all-files` and record actual results. The sample includes Ruff and a local Module 1 unit-test hook scoped to Module 1 Python changes.
4. In a disposable copy, make a behavior change that breaks a known test and confirm the hook fails; restore only that temporary change. Also observe a formatting hook on a throwaway file.
5. Explain why a local hook can be skipped and why a required CI check / protected branch is needed for team enforcement.
6. State what the tests do not prove; recommend human review for policy, authorization, and untested behavior.

## Deliverable

Hook-to-risk matrix, captured successful and intentionally detected run, and CI/branch-protection recommendation. Do not claim a local pass proves application correctness or security.
