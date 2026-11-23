---
layout: default
title: Demos
permalink: /demos/
nav_order: 3
---

# Course demos

Demo projects are organized by module and are Python-focused for this course delivery.

## Module 1 Python project

The starter project is a small, local ticket-service package. It uses only the Python standard library and includes baseline unit tests.

- [Open the demo source in the repository](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/module-1-python)
- [Open the custom agents](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/.github/agents)
- [Open the Agent Skill](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/.github/skills/python-test-workflow)

Open the repository root in VS Code to use its workspace agents and skill. Run the baseline tests from the demo directory before starting a lab.

## Module 3 — Service-onboarding prompt input

- [Example service layout](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-3-python/service-layout.md)
- Reusable prompt: `.github/prompts/new-service-onboarding.prompt.md`

## Module 4–6 — Python database-context tool

The shared Python starter is organized as a progression: Module 4 selects a supported tool pattern and designs the contract; Module 5 extends and tests a schema-only FastAPI API; Module 6 exposes the new summary operation through MCP and verifies a real Copilot call. The project is a local fixture/MySQL demo, not a hosted webhook service or an operational-record API.

- [Module 4–6 Python demo source](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/module-4-6-python)

## Module 7 — Governance exercises

- [Policy review scenarios](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/module-7-governance/policy-review.md)
- [Usage planning worksheet](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-7-governance/usage-plan.csv)
- [Local quality-gate example](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-7-governance/pre-commit-config.yaml)

## Module 8 — Workflow specifications

- [Dependency-aware workflow guide](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-8-workflows/workflow-guide.md)
- [Conditional decision cases](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-8-workflows/decision-cases.md)

## Module 9 — Capstone starter

- [Customer Account Health Dashboard feature request](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/capstone-python)
- [Capstone starter README](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/capstone-python/README.md)

The capstone demo loads [sample account rows](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/capstone-python/sample_accounts.csv) from CSV into its in-memory repository. A matching [optional MySQL seed](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/capstone-python/seed_mysql.sql) is for disposable local Workbench inspection only; the capstone app does not connect to it. The Modules 4–6 MCP tool supplies schema metadata only; it does not return capstone records or operational telemetry.
