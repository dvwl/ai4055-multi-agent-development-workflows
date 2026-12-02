---
layout: default
title: "Capstone Lab 2: Ground and approve the plan"
permalink: /exercises/module-9/ground-and-plan/
parent: "Module 9: Integrated Capstone Project"
nav_order: 2
---

# Capstone Lab 2: Ground and approve the plan

**Time:** 30 minutes · **Mode:** team with technical lead

## Task

1. Review global and scoped instructions, custom agents, skills, and workflow prompts.
2. Inspect the Python starter and tests. Identify which behavior already exists and what is missing.
3. If the Module 4–6 MCP API is available, retrieve schema metadata and record the tool result/source. The current API does not return operational telemetry or account/order records; mark those unavailable unless the facilitator supplies a separately reviewed tool.
4. Ask Copilot for an architecture and dependency-aware implementation plan by pasting:

   ```text
   Inspect the capstone's global/scoped instructions, custom agents, skills, prompts, Python starter, and tests. Identify existing behavior versus missing requirements. If the local Modules 4–6 MCP API is available, retrieve schema metadata only and record its source; do not claim it provides operational telemetry or account/order records. Propose an architecture and dependency-aware implementation plan tied to the requirements and repository paths. Include role/tenant boundaries, result limits, public contracts, and tests. Stop for a human lead to approve or request changes; do not treat your own approval as authorization to implement.
   ```
5. Review the plan against role/tenant boundaries, result limits, tests, and public contracts.
6. A human lead records approval or sends it back with specific changes. Do not treat Copilot's own approval as the gate.

## Deliverable

Approved plan, dependency map, test matrix, context evidence, and a list of decisions intentionally left unresolved.
