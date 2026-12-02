---
layout: default
title: "Lab 2: Custom agents"
permalink: /exercises/module-1/custom-agents/
parent: "Module 1: Copilot Multi-Agent Architecture"
nav_order: 2
---

# Lab 2: Design and verify specialist agent roles

**Suggested duration:** 25 minutes

## Objective

Configure reusable, role-focused agents and verify that their instructions and tool choices fit their responsibilities.

## Agent roles

The workspace examples are:

- `python-work-planner` — inspect the project and return a plan without editing.
- `python-implementer` — implement an approved, bounded Python change and run relevant tests.
- `python-reviewer` — inspect changes and tests, then report actionable findings without editing.

The course profile also uses two contrasting role examples:

- **Security Auditor:** inspect trust boundaries and report evidence-backed findings; do not edit.
- **Boilerplate Generator:** create only approved scaffolding in named files; stop when requirements are missing.

These are role designs, not security guarantees. Configure the tools available to each agent and verify actual tool activity.

## Task

1. In VS Code, open the Agent Customizations editor from the Command Palette (**Chat: Open Customizations**) and select **Agents**.
2. Inspect the workspace agents. Confirm the planner and reviewer are read-oriented; compare their instructions with the implementer's.
3. Create a custom agent in the workspace, or adapt one of the examples. Workspace agent files use `.github/agents/<name>.agent.md`. For the Security Auditor, ask Copilot to draft the file by pasting:

   ```text
   Inspect the existing workspace agents under `.github/`. Design a read-only Security Auditor for this repository with a narrow purpose, the inputs it needs, an evidence-based findings format, a clear stop condition, and only the tools it needs to inspect code. Show me the proposed `.github/agents/security-auditor.agent.md` before changing files. After I approve it, create only that agent file, then tell me how to select it in a fresh VS Code Chat and verify its actual tool activity on a bounded review. Do not edit application code. If time remains, suggest an extra challenge that contrasts this auditor with a bounded Boilerplate Generator.
   ```

   Review the proposed tool list and file before approving creation.
4. Give it a specific purpose, the input it needs, the actions it may take, and a useful output format.
5. Start a fresh chat, select the agent from the **Agent dropdown**, and give it a small task that can be checked against the repository. The agent name is a picker selection; paste the task as the chat message rather than typing `/security-auditor`.
6. Review its response and tool activity. Do not infer that a “do not edit” sentence alone restricts the available tools.

## Individual build

Create or adapt one of the profile roles rather than only reading the supplied samples. Compare a read-only auditor with a bounded scaffold generator. Give each a narrow mission, inputs, output format, stop condition and appropriate tools. Run one in-scope task and one task outside its scope; record the behavior and tool calls.

## Deliverable

Show the agent file and one verification run. Explain which tools the role needs and what evidence demonstrates that it behaved as intended.

## Reflection

Could ordinary repository instructions or a one-time request do this job? What recurring behavior justifies a separate custom agent? Which part of your design is guidance rather than enforceable permission?

## Checkpoint

Could the same job be handled by the default agent with a one-time prompt? If so, explain what recurring instructions, tool scope, or output format makes a custom agent worthwhile.
