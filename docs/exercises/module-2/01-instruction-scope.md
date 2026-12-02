---
layout: default
title: "Lab 1: Map instruction scope"
permalink: /exercises/module-2/instruction-scope/
parent: "Module 2: Rules and Constraints Engineering"
nav_order: 1
---

# Lab 1: Map instruction scope

**Time:** 30 minutes · **Mode:** pairs

## Goal

Decide which constraints belong in repository-wide instructions, path-specific instructions, custom-agent role instructions, or a one-time task prompt.

## Try it

Open the repository root in VS Code. Inspect:

- `.github/copilot-instructions.md`
- `.github/instructions/python-source.instructions.md`
- `.github/instructions/python-tests.instructions.md`
- `.github/agents/python-reviewer.agent.md`
- `.github/prompts/08-refactor-plan.prompt.md`
- `demos/module-4-6-python/database_context/main.py` — API boundary
- `demos/module-4-6-python/database_context/providers.py` — fixture/MySQL data access
- `demos/module-4-6-python/tests/test_api.py` — API contract tests

Classify each rule in this worksheet:

| Example rule | Intended scope | Why? |
|---|---|---|
| Never commit secrets |  |  |
| Use parameterized SQL in the database adapter |  |  |
| Keep schema access inside the provider; do not add arbitrary SQL |  |  |
| Review only; do not modify files |  |  |
| For this change, preserve the current public function signature |  |  |

Ask Copilot which instructions should apply to `main.py`, `providers.py`, and `tests/test_api.py`. Paste:

```text
Inspect `.github/copilot-instructions.md`, the Python source and test instruction files, the Python reviewer agent, and `.github/prompts/08-refactor-plan.prompt.md`. For `demos/module-4-6-python/database_context/main.py`, `providers.py`, and `tests/test_api.py`, map which rules apply and explain why. Classify the sample rules as repository-wide, path-specific, agent-role, or one-time task guidance. Verify the paths and `applyTo` patterns; separate guidance from actual enforcement. Do not edit files.
```

Verify the paths and frontmatter yourself; do not treat the model's explanation as proof that a rule was loaded.

## Example response

The example distinguishes guidance from checks that only run when invoked. Verify the paths and workflow status in your own workspace.

![VS Code Copilot response mapping repository and Python-scoped instructions to source and test files.](../../assets/images/module-2/instruction-scope-plan.png)

## Individual extension

Add one proposed rule for the API or provider path, then decide the narrowest scope that still makes it reusable. The sample has no UI folder; do not invent one. Identify one rule that must be enforced outside the prompt (for example, through CI or repository permissions).

## Evidence

Submit the completed classification table, the files you inspected, and one paragraph describing what instruction files can guide versus what only platform controls can enforce.
