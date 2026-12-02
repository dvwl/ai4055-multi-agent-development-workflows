---
layout: default
title: "Capstone Lab 1: Analyze requirements"
permalink: /exercises/module-9/analyze-requirements/
parent: "Module 9: Integrated Capstone Project"
nav_order: 1
---

# Capstone Lab 1: Analyze requirements

**Time:** 25 minutes · **Mode:** team

## Task

Use `demos/capstone-python/feature-request.md` as the source. Ask Copilot to produce a structured feature analysis by pasting this prompt, but do not implement anything:

```text
Read `demos/capstone-python/feature-request.md` and inspect `sample_accounts.csv`, the starter models, service, tests, and optional `seed_mysql.sql` if available. Produce a structured feature analysis covering business objective, user roles, functional/non-functional requirements, data, API, security, acceptance criteria, assumptions, and open questions. Trace each requirement to existing code, a proposed change, or missing evidence. Explicitly flag unresolved health thresholds, authorization policy, export behavior, and freshness rules, and assign each question to a human approver. Do not implement anything; stop if an unresolved decision affects authorization or tenant access.
```

1. Attach the feature request and inspect `sample_accounts.csv`, the starter models/service/tests, and (if available) the matching optional `seed_mysql.sql`.
2. Produce sections for business objective, user roles, functional and non-functional requirements, data, API, security, acceptance criteria, assumptions, and open questions.
3. Trace each requirement to either an existing file, a proposed change, or missing evidence.
4. Highlight unresolved health thresholds, authorization policy, export behavior, and freshness rules. Assign each question to a human approver.
5. Peer-review the analysis for invented fields, unsupported policy, or acceptance criteria that cannot be tested.

## Example analysis

This example grounds the request in the starter and leaves health, authorization, export, freshness, and host-integration decisions for human approval.

![VS Code Copilot requirement map with existing files, tenant-scope evidence, and unresolved dashboard decisions.](../../assets/images/module-9/feature-analysis-decisions.png)

## Deliverable

`feature-analysis.md`, a requirements traceability table, and an open-question log with an owner. Stop before implementation if any unresolved item changes authorization or tenant access.
