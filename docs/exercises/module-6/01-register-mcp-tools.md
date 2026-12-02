---
layout: default
title: "Lab 1: Register the MCP tools"
permalink: /exercises/module-6/register-mcp-tools/
parent: "Module 6: Hands-On Technical Lab"
nav_order: 1
---

# Lab 1: Register the MCP tools

**Time:** 40 minutes · **Mode:** instructor demo, then individual setup

## Objective

Connect Copilot to the stdio MCP server that calls the local API. The MCP server and API are distinct processes; neither is configured by the custom-agent file alone.

## Steps

1. Complete Module 5 in fixture mode and confirm the API is running on `127.0.0.1:8000`.
2. Set `CONTEXT_API_KEY` in the environment used to launch VS Code, matching the local API key. Do not paste the secret into chat or commit it.
3. Copy `copilot-mcp-config.example.json` to the supported **user-level Copilot `mcp-config.json`** location or use the Agent Customizations MCP editor. Replace the sample executable and working-directory paths with local absolute paths. Ask Copilot to review only the redacted configuration by pasting this prompt; do not paste secret values:

   ```text
   Review the MCP configuration example at `demos/module-4-6-python/copilot-mcp-config.example.json` for this local fixture setup. Explain which paths must be replaced on my machine, how the server receives `CONTEXT_API_KEY` without storing its value in the config, and which startup/trust prompts I should verify. Do not edit the configuration, request or reveal secrets, or enable the server. Cite the config fields and the current VS Code MCP documentation.
   ```
4. Add the new `get_table_summary` tool to the MCP server and its tool allowlist, then review the server command, six named tools, environment references, and startup/trust prompts before enabling it.
5. Restart or reload the Copilot session as needed; check the selected harness and inspect the tool inventory.
6. Ask Copilot for a table summary. Expand the `get_table_summary` call and verify the output against the fixture/API.

Current config locations and fields vary by harness. Use the current [VS Code MCP setup guide](https://code.visualstudio.com/docs/agent-customization/mcp-servers) and [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration). Do not copy secrets to a shared workspace `.mcp.json`.

## Example workflow captures

The first capture shows the local fixture setup and registration checks; the second focuses on tool verification and failure diagnosis. Neither includes key values.

![VS Code checklist for starting the fixture API, registering databaseContext, checking its tools, and verifying a real call.](../../assets/images/module-6/mcp-registration-steps.png)

![VS Code checklist for verifying MCP tool results and diagnosing startup, API, authentication, and provider failures.](../../assets/images/module-6/mcp-tool-verification.png)

## Troubleshooting evidence

Record whether the failure is MCP startup, API connectivity, API authentication, MySQL/fixture provider, or Copilot tool selection. Capture the safe error only—never credentials.

## Deliverable

Local configuration path (without secret values), discovered tool names, one expanded tool trace, and one verified response.
