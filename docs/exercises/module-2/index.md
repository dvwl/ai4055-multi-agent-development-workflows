---
layout: default
title: "Module 2: Rules and Constraints Engineering"
permalink: /exercises/module-2/
parent: Exercises
nav_order: 2
---

# Module 2: Rules and Constraints Engineering

Learn to guide Copilot with repository-wide instructions, path-specific rules, and a task boundary. The examples use the Python FastAPI schema service; instructions guide behavior but do not replace tests, tool permissions, or human review.

## Prerequisites

- Complete [Module 1](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/).
- Open the repository root in VS Code.
- Run the Module 1 Python demo tests before changing workspace instructions.
- Inspect `demos/module-4-6-python/database_context/` as the API/data-provider example. The service is fixture-first; no UI folder is present.

The Module 2 plan-only exercises need no extra packages. Running the schema API tests requires Python 3.11+ and the demo requirements; fixture mode does not require MySQL.

## Lab pages

1. [Map instruction scope](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-2/instruction-scope/)
2. [Write and test instructions](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-2/write-test-instructions/)
3. [Constrained multi-file refactor](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-2/constrained-refactor/)

## Labs

1. Inspect the current microservice conventions and identify where rules belong.
2. Open **Chat: Open Customizations → Instructions** or edit `.github/copilot-instructions.md` directly. Copilot can suggest a draft, which you must verify and refine.
3. Add or test scoped `applyTo` rules for the API, provider/data, and test files.
4. Use the rulebook to plan a bounded change, then verify paths, diff, and tests where the environment is prepared.

Do not ask Copilot to “make the rules deterministic.” Instructions reduce unwanted variation but do not enforce permissions or guarantee compliance.

## Exercise

Use `demos/module-4-6-python/` as the microservice example for instruction generation and API/data/test conventions. For a separate transfer exercise, use the Module 1 ticket demo to move selection behavior into a focused service function while preserving existing helpers.

Before implementation, require a plan that names the files, acceptance criteria, and tests. Keep the change limited to the Python source and tests. Do not introduce a database, new dependency, or public API.

## Deliverable and success criteria

- A reviewed `.github/copilot-instructions.md` draft with repository-wide architecture and formatting guidance.
- Scoped `.instructions.md` examples for API, provider/data, and tests, with verified `applyTo` matches.
- A plan or small diff showing the rules were followed; report tests only if run.
- One generated rule that was rejected or refined because it was vague, unsupported, or impossible to enforce through instructions alone.

Instructions are guidance, not a deterministic enforcement mechanism. Validate actual changes and test results.

## Independent challenge

Ask a peer to create a deliberately over-broad or conflicting rule, then use a throwaway branch to observe where it applies. Correct its scope and wording. Record one control that must be enforced outside the prompt (for example, required checks or protected-branch review).
