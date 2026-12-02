---
layout: default
title: Demos
permalink: /demos/
nav_order: 3
---

# Course demos

## How to use the demos

The `demos/` folders are the **shared starter projects and materials for the instructor's live, green-screen walkthroughs**. The instructor opens this page, follows the matching exercise in VS Code, and demonstrates the core workflow through its normal success criteria—then stops before the stretch goal. Learners may follow along in their own clone or observe. During the dedicated lab/exercise period, learners use the exercise page to attempt the stretch goal or individual variation. The demos and exercises are two views of the same hands-on work, not separate tracks.

Start with [Module 0](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-0/) to sign in, clone the repository, open its root in VS Code, and locate Copilot Chat. Each exercise lab has a **task-specific prompt learners can copy and paste directly into Copilot Chat**; the presenter can use the same prompt for the live walkthrough.

### Suggested delivery flow

1. **Before class:** Learners complete Module 0 and open the repository root in VS Code.
2. **Live demo:** Open the relevant demo and exercise pages. Run the copy/paste prompts and show the core workflow, checks, and evidence. Pause before the stretch goal.
3. **Dedicated learner practice:** Learners continue from the stretch goal or individual variation at their own pace. They can use the same prompts and compare their evidence with the demo.
4. **Debrief:** Review results, decisions, and common issues; distinguish what was demonstrated from what learners verified themselves.

### Module 1 — Python project and Security Auditor walkthrough

The starter is a local ticket-service package with baseline tests. Open the repository root in VS Code so workspace customizations under `.github/` are available.

- [Module 1 Python demo source](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/module-1-python)
- [Workspace custom agents](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/.github/agents)
- [Agent Skill example](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/.github/skills/python-test-workflow)
- [Module 1 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/)

**Instructor demo prompt — paste into VS Code Copilot Chat:**

```text
Explain this codebase. I'm trying to understand how to first setup a security auditor agent.
```

Follow the response by adding a workspace Security Auditor through **Chat: Open Customizations → Agents**, then test it in a fresh chat. For a first code task, review only the ticket-service code and its directly related tests; verify the agent's tools and actual tool activity rather than relying on read-only wording alone.

### Module 2 — Rules and constraints

There is no separate Module 2 demo folder. Use the shared Module 1 repository and the instruction/agent samples as the instructor walkthrough, then follow the Module 2 exercises.

```text
Inspect the repository's Copilot instruction and custom-agent files. For the Python source, Python tests, and reviewer agent, map which guidance applies and explain how you verified each scope. Separate prompt guidance from checks or permissions that actually enforce behavior. Do not edit files.
```

### Module 3 — Service-onboarding prompt

- [Example service layout](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-3-python/service-layout.md)
- Reusable prompt: `.github/prompts/new-service-onboarding.prompt.md`
- [Module 3 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-3/)

```text
Use `.github/prompts/new-service-onboarding.prompt.md` with `demos/module-3-python/service-layout.md` to produce a repository-grounded onboarding checklist for a notification-preferences service. Inspect the relevant files before making claims. Label each item verified, assumed, or unanswered. Do not implement anything.
```

### Modules 4–6 — Python database-context tool

The same Python starter progresses from choosing an integration pattern (Module 4), to extending and testing a schema-only FastAPI API (Module 5), to registering an MCP tool and verifying a real Copilot call (Module 6). This is a local fixture/MySQL demo, not a hosted webhook or operational-record API.

For learners new to FastAPI, start with the [FastAPI primer](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-4/fastapi-primer/) before the API walkthrough. It explains how a request passes through a route, dependencies, provider, and tests.

- [Module 4–6 Python demo source](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/module-4-6-python)
- [Module 4 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-4/)
- [Module 5 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-5/)
- [Module 6 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-6/)

```text
Inspect the Modules 4–6 Python demo and its tests. Explain the request path from Copilot through the MCP tool and API to the schema provider. State what data the tool returns and what it does not return. Cite the relevant files and identify which local setup steps are needed for the current module. Do not change files.
```

### Module 7 — Governance exercises

- [Policy review scenarios](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-7-governance/policy-review.md)
- [Usage planning worksheet](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-7-governance/usage-plan.csv)
- [Local quality-gate example](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-7-governance/pre-commit-config.yaml)
- [Module 7 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-7/)

```text
Use the Module 7 policy scenarios and usage-plan worksheet to prepare a short governance review. Identify the policy decision, data/code provenance questions, model or resource assumptions, and a quality gate that could verify the proposed control. Distinguish documented facts from assumptions; do not invent license or plan entitlements.
```

### Module 8 — Workflow specifications

- [Dependency-aware workflow guide](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-8-workflows/workflow-guide.md)
- [Conditional decision cases](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/module-8-workflows/decision-cases.md)
- [Module 8 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-8/)

```text
Read the Module 8 workflow guide and decision cases. Propose a dependency-aware sequence for the described multi-file task. Show prerequisites, parallelizable work, decision gates, verification, and recovery paths. Do not execute the workflow; call out missing inputs instead of guessing.
```

### Module 9 — Capstone starter

- [Customer Account Health Dashboard feature request](https://github.com/dvwl/ai4055-multi-agent-development-workflows/tree/main/demos/capstone-python)
- [Capstone starter README](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/capstone-python/README.md)
- [Module 9 exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-9/)

The capstone demo loads [sample account rows](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/capstone-python/sample_accounts.csv) from CSV into its in-memory repository. The optional [MySQL seed](https://github.com/dvwl/ai4055-multi-agent-development-workflows/blob/main/demos/capstone-python/seed_mysql.sql) is for disposable local Workbench inspection only; the capstone app does not connect to it.

```text
Read the Module 9 capstone README and feature request. Summarize the user need, constraints, acceptance criteria, and unanswered questions. Inspect the starter code and tests for relevant evidence, then propose a small implementation plan. Do not edit files until the team approves the plan.
```
