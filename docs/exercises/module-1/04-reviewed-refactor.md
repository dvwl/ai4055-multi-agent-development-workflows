---
layout: default
title: "Lab 3: Human-reviewed multi-file refactor"
permalink: /exercises/module-1/reviewed-refactor/
parent: "Module 1: Copilot Multi-Agent Architecture"
nav_order: 3
---

# Lab 3: Run a human-reviewed multi-file refactor

**Suggested duration:** 20 minutes

## Objective

Use distinct agent roles in sequence to make a bounded Python change while keeping the developer in control.

## Change request

Refactor the ticket-query service to add one `find_tickets` operation with optional status and minimum-priority filters. It must return tickets:

- matching the requested filters (the lab request will ask for open tickets at priority 2 or higher);
- ordered by descending priority, then ascending ticket ID.

Keep the input collection unchanged. Preserve the existing helper behavior, and add tests for the new operation and its edge cases.

## Workflow

1. Run the inspect-and-plan task from [Lab 1](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/inspect-and-plan/). Select an available model and review the files and assumptions the planner cites. For a guided sequence, paste this prompt into a general-purpose Agent chat:

   ```text
   Use the planner, implementer, and reviewer agents in sequence to add `find_tickets` to the Module 1 ticket service. It must support optional status and minimum-priority filters, order by descending priority then ascending ticket ID, preserve the input and existing helper behavior, and include edge-case tests. First inspect and propose a plan with the exact files and tests; wait for my approval before implementing. After implementation, run `python -m unittest discover -s tests -v` from `demos/module-1-python/` in the VS Code integrated terminal, show the actual output, and show the diff. Then ask the reviewer agent for findings only; do not let it edit. Stop for my decision on any proposed fix. Do not claim a test passed unless you ran it.
   ```
2. Select the implementer only after you approve the plan. Ask it to implement the change and run the relevant tests. From `demos/module-1-python/`, the command is:

   ```powershell
   python -m unittest discover -s tests -v
   ```
3. Inspect the diff and run the tests yourself. Check filtering, ordering, tie-breaking, empty input, and input immutability.
4. Select the reviewer. Ask for actionable findings against the refactored service and tests; do not ask it to implement fixes.
5. Decide which findings are valid. If you request a fix, review the new diff and test evidence again.

## Prompt boundary

Use a short task prompt that makes scope and approval explicit:

```text
Add `find_tickets` with the requested filters and ordering. Change only the service and its tests; preserve existing helpers and input, add the edge-case tests, and wait for my approval after your plan.
```

## Individual challenge

Repeat the sequence with a different minimum priority or an additional status filter. Before implementation, write down what behavior must remain unchanged. After the reviewer responds, classify each finding as valid, not applicable, or requiring clarification, with a brief evidence-based reason.

## Expected evidence

- A small, relevant diff.
- Tests that pass locally, with the exact command recorded.
- A reviewer report grounded in the changed files.
- A short handoff note describing what you accepted, rejected, or asked to change.

The roles are invoked sequentially by the learner. This lab teaches role boundaries and review, not automatic orchestration or parallel edits.

## Debrief

Which handoff saved repetition? Where did you still need to inspect code or make a decision? What evidence would another engineer need to reproduce your conclusion?
