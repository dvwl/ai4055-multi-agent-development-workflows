---
layout: default
title: "Module 1: Copilot Multi-Agent Architecture"
permalink: /exercises/module-1/
parent: Exercises
nav_order: 1
has_children: true
---

# Module 1: Introduction to Copilot Multi-Agent Architecture

## Before you start

- New to GitHub Copilot or not sure how to clone the repository? Complete [Module 0: GitHub Copilot introduction](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-0/) first.
- VS Code with GitHub Copilot enabled and access to Agent Mode.
- Python 3.9 or later.
- This repository opened as the VS Code workspace root so its `.github/agents/` and `.github/skills/` customizations are available.

The exact labels in VS Code can vary by version. The labs focus on the workspace files and on verifying what Copilot actually does.

## Learning outcomes

- Explain how a tool-using coding agent differs from inline completion.
- Trace the lifecycle from prompt and environment context through planning, iterative changes, evaluation and report.
- Choose an available model for a bounded task and explain the choice.
- Compare specialist roles such as Security Auditor and Boilerplate Generator.
- Use prompt boundaries and human review for a first multi-file Python refactor.

## Lab sequence

1. [Inspect the starter project, select a model, and trace the agent lifecycle](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/inspect-and-plan/)
2. [Design and verify specialist agent roles](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/custom-agents/)
3. [Run the human-reviewed multi-file refactor](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/reviewed-refactor/)

**Optional extension:** [Create and verify an Agent Skill](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/agent-skill/) if time permits.

[Open the Python demo project](https://dvwl.github.io/ai4055-multi-agent-development-workflows/demos/)

## Success criteria

At the end, you should be able to show:

- A model-selection rationale and repository-grounded plan with file paths and assumptions.
- A specialist-role comparison with tool scopes and verified behavior.
- A prompt boundary naming allowed files, preserved behavior and acceptance tests.
- A reviewed Python change, relevant test output and an accurate completion report.

The example agents and skill are in `.github/agents/` and `.github/skills/`. Treat them as inspectable examples; change them on a branch or make copies when performing setup. Model names and availability vary by VS Code version and plan; verify the current selector rather than promising a fixed entitlement. The skill is enrichment, not a core profile outcome.
