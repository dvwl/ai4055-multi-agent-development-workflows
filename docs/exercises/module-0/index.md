---
layout: default
title: "Module 0: GitHub Copilot introduction"
permalink: /exercises/module-0/
parent: Exercises
nav_order: 0
---

# Module 0: GitHub Copilot introduction

**Start here before Module 1.** This short setup gets your GitHub account, VS Code workspace, and Copilot Chat ready for the instructor walkthroughs and hands-on labs.

In live walkthroughs, the instructor uses the same prompts shown on the exercise pages to demonstrate the core workflow, then stops before stretch goals. Learners can follow along or observe, and attempt the stretch goal during dedicated lab time.

## Learning outcomes

- Sign in to GitHub and confirm that GitHub Copilot is available to you.
- Clone the course repository and open its root folder in VS Code.
- Find Copilot Chat, start an Agent conversation, and understand where chat history lives.
- Follow the Security Auditor demonstration, then verify one additional behavior yourself.

## 1. Prepare your accounts and tools

1. If you do not already have a GitHub account, [create one](https://github.com/signup) and verify your email. Use the account provided by your organization if your course coordinator has assigned one; do not create a second account unnecessarily.
2. Confirm that GitHub Copilot is enabled for the account you will use. Availability and features depend on the current plan and any organization policy. If you cannot use Copilot Chat or Agent mode, ask your course coordinator before class.
3. Install [Visual Studio Code](https://code.visualstudio.com/download) and [Git](https://git-scm.com/downloads). Sign in to GitHub in VS Code and complete the GitHub Copilot setup described in the [VS Code Copilot setup guide](https://code.visualstudio.com/docs/setup/copilot).

The [GitHub.com Copilot quickstart](https://docs.github.com/en/copilot/get-started/quickstart-for-using-github-copilot-on-github-com) is a useful introduction to Copilot on GitHub.com. The course exercises use **GitHub Copilot in VS Code**, so continue with the workspace setup below as well.

## 2. Download and open the course repository

The recommended option is to clone the repository so you can keep your work and pull course updates.

1. In VS Code, open the Command Palette and run **Git: Clone** (or choose **Clone Git Repository** on the Welcome page).
2. Paste this repository URL:

   ```text
   https://github.com/dvwl/ai4055-multi-agent-development-workflows.git
   ```

3. Choose a local folder for the clone, then select **Open** when VS Code offers to open the repository.
4. Open the **repository root**: the folder containing `docs/`, `demos/`, and `.github/`. Do not open only `demos/module-1-python/`; workspace agents and instructions are in the root `.github/` folder.

If Git is unavailable on your computer, use the repository's **Code → Download ZIP** option on GitHub, extract it, and open the extracted repository root in VS Code. A ZIP is a one-time copy and will not receive Git updates.

## 3. Find Copilot Chat in VS Code

- Open **Chat** from the Activity Bar or the **View** menu. In some VS Code layouts Chat opens as an editor tab; the location and icons vary by version.
- Start a **New Chat** and choose **Agent** in the mode selector for the repository tasks in this course. To use a custom agent created during the course, select it from the **Agent dropdown**, then paste the task prompt as a normal chat message; do not type the agent name as a slash command. If Agent mode is unavailable, verify your Copilot access and VS Code setup with the course coordinator.
- Your conversation is shown in the VS Code Chat view and may be available from its chat history. It is **not automatically saved as a file in the repository**. Save important prompts or outputs explicitly when an exercise asks you to.

## 4. Follow the Security Auditor demo

During the demo, paste this prompt into a new Copilot Chat:

```text
Explain this codebase. I'm trying to understand how to first setup a security auditor agent.
```

The instructor will show how to check Copilot's repository explanation, inspect its suggested workspace-agent instructions, add the agent through **Chat: Open Customizations → Agents**, then start a fresh chat and test the selected agent on a bounded review. Follow along in your own clone. Treat the agent's read-only wording as guidance: inspect its configured tools and the actual tool activity, and independently verify any security claim.

![VS Code Copilot Chat walkthrough showing the starter prompt and a proposed read-only Security Auditor agent.](../../assets/images/module-0/copilot-chat-security-auditor-demo.png)

*Example captured during the mentor walkthrough. VS Code labels and layout can vary by version.*

### Your extra step

After the instructor's demonstration, select one source file and its related tests in the Module 1 demo. Ask the Security Auditor to review only those files and cite actionable findings with file paths and evidence. Inspect its configured tools before testing an out-of-scope request. If edit tools are excluded, ask it to change a file and verify from tool activity and the working tree that it could not. If edit tools are available, do not make a real change; record the configuration gap instead. Do not treat a clean review as proof that the code is secure.

## Copy-and-paste setup prompt

Use this prompt if you want Copilot to guide your setup before the demonstration:

```text
I am preparing for the AI4055 GitHub Copilot course. Inspect this repository and explain how to open it as a VS Code workspace and find the workspace customizations. Then give me the steps to create a read-only Security Auditor custom agent for this repository, including a suitable purpose, output format, and minimal read/search tool scope. Do not create or edit files yet. Point to the repository evidence you used, call out anything that depends on my Copilot access or VS Code version, and stop so I can review the proposal.
```

## Ready for Module 1?

Continue to [Module 1: Introduction to Copilot Multi-Agent Architecture](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/). Its labs use the same repository and build on the Security Auditor walkthrough.
