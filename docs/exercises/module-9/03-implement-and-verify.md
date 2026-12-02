---
layout: default
title: "Capstone Lab 3: Implement and verify"
permalink: /exercises/module-9/implement-and-verify/
parent: "Module 9: Integrated Capstone Project"
nav_order: 3
---

# Capstone Lab 3: Implement and verify

**Time:** 45 minutes · **Mode:** operator + QA reviewer

## Approved implementation slice

Choose one slice from the approved plan that does **not** depend on unresolved health thresholds or authorization policy. Good candidates include validating pagination, preserving tenant scoping, status filtering, or adding a summary over already authorized records.

## Steps

1. Confirm allowed files and acceptance criteria with the technical lead. After approval, paste:

   ```text
   Using the team's approved capstone plan, select one approved implementation slice that does not depend on unresolved health thresholds or authorization policy. Confirm the allowed files and acceptance criteria with me first. Implement the slice in dependency order, preserve tenant scoping, and add focused tests for empty results, invalid input, pagination bounds, and cross-tenant separation as applicable. From `demos/capstone-python/`, run `python -m unittest discover -s tests -v` in the VS Code integrated terminal and show the actual output. Then run `python demo.py` and show its output so I can observe the synthetic demo. Inspect the full diff and report only checks/commands you actually ran. If no safe approved slice exists, stop and explain the blocker instead of guessing.
   ```
2. Implement in dependency order with small checkpoints.
3. Add focused tests, including empty results, invalid input, pagination bounds, and cross-tenant separation as applicable.
4. Run the exact documented command from `demos/capstone-python/`:

   ```console
   python -m unittest discover -s tests -v
   ```

5. From `demos/capstone-python/`, run the starter demo and inspect the complete diff. The terminal command is:

   ```powershell
   python demo.py
   ```

   To have Copilot run it for a live walkthrough, paste:

   ```text
   From `demos/capstone-python/`, run `python demo.py` in the VS Code integrated terminal. Do not edit files. Show the actual terminal output and briefly explain that it displays synthetic accounts for the `north` tenant. If the command fails, report the error instead of summarizing expected output.
   ```

   Separate failures caused by the change from environment or pre-existing issues.
6. Ask QA to map each accepted criterion to test evidence; do not claim unrun checks passed.

## Baseline test evidence

These five tests verify the starter only; they do not implement or approve the unresolved dashboard rules.

![VS Code Copilot reports five passing baseline capstone tests and distinguishes them from unresolved feature acceptance criteria.](../../assets/images/module-9/baseline-test-evidence.png)

## Deliverable

Small reviewed diff, tests, command output, and a requirement-to-test trace. If a policy decision blocks implementation, record the blocker and demonstrate a non-sensitive independent slice instead.
