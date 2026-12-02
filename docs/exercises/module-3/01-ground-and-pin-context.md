---
layout: default
title: "Lab 1: Ground and pin context"
permalink: /exercises/module-3/ground-and-pin-context/
parent: "Module 3: Grounding and Prompt Templates"
nav_order: 1
---

# Lab 1: Ground and pin context

**Time:** 30 minutes · **Mode:** guided, then individual

## Goal

Use workspace discovery to find evidence, then inspect and attach the files that should stay in scope.

## Task

Use the Module 1 ticket service or the Module 4–6 Python API.

1. Ask `#codebase` or workspace search to locate the service entry point, its tests, and the documented test command. Ask for paths and short evidence, not a repository-wide summary.
2. Open the files and verify the claims. Record one candidate file that search missed or returned as a false positive.
3. Attach the source, tests, and relevant instructions using the context picker or file-reference controls available in your VS Code version.
4. Ask for a plan to add a narrowly scoped behavior. Paste this prompt, then open and pin the cited source, tests, and applicable instructions:

   ```text
   In the Module 1 ticket service, find the service entry point, its tests, and the documented test command. Use workspace search or `#codebase` for discovery, then give me exact paths and short evidence rather than a repository-wide summary. Propose a narrowly scoped change to add a filtered `find_tickets` operation, separating verified facts, assumptions, and unknowns. Do not edit files. I will open and pin the source, tests, and applicable instructions and verify the citations myself.
   ```
5. Do not edit files. Ask a peer to verify two cited paths and the acceptance criteria.

## Example evidence map

This is one possible checklist; confirm its file paths and evidence in your own workspace.

![VS Code Copilot checklist grounding an onboarding prompt in the service, tests, and README.](../../assets/images/module-3/ground-and-pin-context.png)

## Independent variation

Repeat with another demo directory or choose different test files. Compare how the evidence set changes and which files you pinned deliberately.

## Deliverable

An evidence map (claim → path → verification), the pinned context list, and one context gap you would resolve before implementation.

`#codebase` is a discovery aid; it does not mean every repository file was loaded into the model context.
