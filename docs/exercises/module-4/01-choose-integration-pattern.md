---
layout: default
title: "Lab 1: Choose the integration pattern"
permalink: /exercises/module-4/choose-integration-pattern/
parent: "Module 4: Copilot Extensibility Architecture"
nav_order: 1
---

# Lab 1: Choose the integration pattern

**Time:** 25 minutes · **Mode:** pairs

## Objective

Choose an extension path based on who initiates the interaction and which Copilot surface must use it.

## Scenarios

For each case, name the likely component and explain the boundary:

1. Copilot should read the current schema of a local training database.
2. An external build platform sends a deployment-completed event to an internal service.
3. Engineers need a reusable, read-only code-review role.
4. A Python application needs to create and control Copilot sessions programmatically.

Consider custom agent, MCP server/tool, backend API, webhook, IDE extension, and Copilot SDK. Do not treat them as synonyms.

## Steps

1. Before sketching, paste this prompt into Copilot Chat to compare the scenarios and integration patterns:

   ```text
   Analyze the four scenarios in this lab and recommend the right extension pattern for each: custom agent, MCP server/tool, backend API, webhook, IDE extension, or Copilot SDK. For each, show the initiating actor, Copilot surface, transport, authentication and authorization owners, data boundary, and one rejected alternative. Pay special attention to why a user-initiated local schema lookup is not a webhook. Check current VS Code support where relevant, cite sources, and do not implement anything.
   ```

2. Sketch user → Copilot surface → agent → tool client → backend → protected system.
3. Mark the initiating actor, transport, authentication owner, authorization owner, and data boundary.
4. Identify which capability the custom agent file configures and which capability the actual tool server provides.
5. Check current VS Code support for the target harness before committing to an integration.
6. Swap one scenario with another pair and critique their chosen pattern.

## Example request path

The example traces a user-initiated schema lookup through MCP to the local API and rejects a webhook as the wrong interaction pattern.

![VS Code Copilot sequence diagram and evidence map for a schema lookup through Copilot, MCP, and the local API.](../../assets/images/module-4/schema-tool-request-path.png)

## Deliverable

One architecture sketch and a decision table containing chosen pattern, alternative rejected, key dependency, and item to verify in current product documentation.
