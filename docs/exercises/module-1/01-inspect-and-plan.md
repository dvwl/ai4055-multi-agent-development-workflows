---
layout: default
title: "Lab 1: Inspect and plan"
permalink: /exercises/module-1/inspect-and-plan/
parent: "Module 1: Copilot Multi-Agent Architecture"
nav_order: 1
---

# Lab 1: Select a model, inspect and plan before editing

**Suggested duration:** 25 minutes

## Objective

Use Agent Mode to explore an unfamiliar Python workspace and produce an evidence-backed plan without changing files. Choose an available model for the task and state why it fits.

## Setup

1. Open the repository root in VS Code.
2. Open a terminal in `demos/module-1-python/`.
3. Run the baseline tests:

   ```console
   python -m unittest discover -s tests -v
   ```

   Confirm that the tests pass before asking Copilot to change anything.
4. Open the model selector. Choose an available fast model (or simply Copilot Fusion) for this bounded inspection, or a deeper-reasoning model if the repository question requires cross-file trade-offs. Record the model shown and your reason; availability varies by account and editor version. Compare current options in [GitHub's AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison). Copilot Fusion can select models and execution patterns automatically; it is not a single model choice ([Fusion overview](https://docs.github.com/en/copilot/concepts/models/copilot-fusion)).

## Task

Start a new Agent Mode conversation using the selected model, then paste:

```text
Inspect the Module 1 ticket-service code and tests. Explain how a ticket is represented and how the current service filters and sorts tickets, citing the relevant file paths. Propose a `find_tickets` operation with optional status and minimum-priority filters, ordered by descending priority and then ascending ticket ID. Give acceptance criteria, tests for filters, ties, empty input, and input immutability, assumptions, and your model choice rationale. Do not edit files or run commands; stop at the plan.
```

Check that its response:

- Traces how a ticket is represented and how the service filters and sorts tickets.
- Names the files and tests that support its explanation.
- Proposes a multi-file refactor that adds one `find_tickets` operation with optional status and minimum-priority filters, ordered by descending priority and then ticket ID.
- Lists acceptance criteria, tests to add, and assumptions.
- Stops without editing files or running commands.

Use repository search and inspect the named source files yourself. Treat the response as a proposal, not proof.

## Example plan output

This screenshot shows one possible evidence-backed plan. Your response may differ; verify it against the repository yourself.

![VS Code Copilot response showing a ticket-filtering plan and confirming that no files changed.](../../assets/images/module-1/agent-plan-output.png)

## Individual practice

Repeat the task in a fresh chat, changing the minimum priority or filter to a different reasonable value. Compare whether the proposed tests change. Do not edit the files during this lab.

**Stretch:** Ask a second agent to independently find callers/tests. Reconcile the evidence yourself; the reviewer must not modify files.

## Deliverable

Save or capture the plan and model-selection rationale. Check that it cites real files, preserves existing helper behavior, and identifies test cases for filters, ordering, ties, empty input, and input immutability.

## Debrief

Which claims were directly supported by code? Which were assumptions? Did the agent discover every relevant caller? Note one missing piece of context you would attach before implementation.
