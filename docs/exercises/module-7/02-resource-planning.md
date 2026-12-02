---
layout: default
title: "Lab 2: Plan model and resource use"
permalink: /exercises/module-7/resource-planning/
parent: "Module 7: Governance, Licensing, and Resource Allocations"
nav_order: 2
---

# Lab 2: Plan model and resource use

**Time:** 25 minutes · **Mode:** team worksheet

## Task

Use `demos/module-7-governance/usage-plan.csv`. For each scenario, record a fitting workflow, task risk, what evidence is required, and when to escalate:

1. Explain an existing unit test.
2. Plan a change that crosses an API and repository layer.
3. Change authorization or tenant-scoping behavior.
4. Investigate production telemetry (discussion only; do not access production systems).

Copilot usage-based billing is measured in GitHub AI Credits from input, output, and cached tokens at model-specific rates. Check the current [individual billing](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing) or [organization/enterprise billing](https://docs.github.com/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing), [model pricing](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing), and applicable [budgets](https://docs.github.com/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/budgets). Do not copy plan allowances or rates into the worksheet as permanent facts.

Use the model/access policy and actual billing evidence available to your training cohort. If account usage, plan, or budget information is unavailable, mark the estimate **unknown** rather than inventing a limit, price, or multiplier.

## Individual exercise

Choose one task and compare a narrow, staged workflow with a broad “do everything” prompt. Paste this prompt into Copilot Chat to draft the worksheet:

```text
Use `demos/module-7-governance/usage-plan.csv` to create a worksheet for these tasks: explain a unit test, plan an API/repository change, change authorization or tenant scoping, and discuss production telemetry without accessing production. For each, recommend a workflow, assess task risk, identify required verification evidence, and state when to escalate. Use current plan/model/billing evidence only if I provide it; otherwise mark unknown. Do not invent prices or quotas, include personal usage/account details, or edit the shared CSV.
```

Estimate which work can be verified cheaply and which requires a human decision. State a stop/escalation condition.

## Deliverable

Completed worksheet plus a short explanation of how task risk, verification cost, and available entitlements affect model/workflow choice. Do not include private usage or account details in public repo changes.
