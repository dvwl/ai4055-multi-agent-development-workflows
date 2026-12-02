# AI4055 — Pragmatic SDLC Automation

Course site and companion materials for **Pragmatic SDLC Automation: Implementing Multi-Agent Development Workflows with GitHub Copilot**. This single repository is intended to grow to hold the Jekyll site, exercises, and demo projects for Modules 1–9.

## Course information

- **Course code:** AI4055
- **SBL number:** 10001745100
- **Provider:** Dream Catcher Consulting Sdn Bhd
- **Course duration:** 3 days, 9:00 am–5:00 pm
- **Course page:** [AI4055 course outline](https://www.dreamcatcher.asia/training/4055?scroll=1)
- **Current materials:** Setup introduction (Module 0), exercises for Modules 1–9, Python demos, and Copilot workspace customizations.
- **Course structure:** Module 0 covers account and workspace setup; Modules 1–9 span Day 1 (declarative workspace context and agent design), Day 2 (Python pro-code tool extensibility), and Day 3 (governance and lifecycle workflows).

[Start Module 0 →](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-0/) · [Browse all exercises](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/) · [Course Info](https://www.dreamcatcher.asia/training/4055?scroll=1)

## Start here

New learners should:

1. Review the [AI4055 course outline](https://www.dreamcatcher.asia/training/4055?scroll=1).
2. Complete [Module 0: GitHub Copilot introduction](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-0/) to prepare your account and tools, clone the repository, and find Copilot Chat.
3. Continue with [Module 1: Introduction to Copilot Multi-Agent Architecture](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/). Its labs introduce the Python demo, custom agents, and skills before later modules add more tooling.
4. Open the repository root in VS Code so workspace agents, instructions, prompts, and skills are available.

## Before class: install and verify

### Required for the course

- A [GitHub account](https://github.com/signup) with [GitHub Copilot enabled](https://code.visualstudio.com/docs/setup/copilot). Use an organization-provided account and follow its policy when applicable. Agent Mode/model availability depends on your account and organization.
- [Visual Studio Code](https://code.visualstudio.com/download) and the [GitHub Copilot setup for VS Code](https://code.visualstudio.com/docs/setup/copilot). Install Microsoft's [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python) for Python interpreter selection and Pylance diagnostics.
- [Git](https://git-scm.com/downloads) to clone the course repository.
- Python **3.11 or later** for all Python demos, especially Modules 4–6. Modules 1–3 and the capstone use the standard library and can run on Python 3.9+, but Python 3.11+ avoids switching interpreters for the technical labs. Install from [python.org](https://www.python.org/downloads/); on Windows, enable the Python launcher (`py`) if offered.

Clone `https://github.com/dvwl/ai4055-multi-agent-development-workflows.git` using VS Code's **Git: Clone** command or the GitHub page's **Code → Download ZIP** option. Open the repository root (the folder containing `docs/`, `demos/`, and `.github/`) in VS Code. A ZIP works for the exercises but cannot pull updates like a Git clone.

### Python preflight

From the repository root, verify Python and run the standard-library demo tests:

```powershell
py -3.11 --version
Set-Location demos\module-1-python
py -3.11 -m unittest discover -s tests -v
Set-Location ..\..\demos\capstone-python
py -3.11 -m unittest discover -s tests -v
```

For Modules 4–6, create a local virtual environment and install that demo's Python packages. In Windows PowerShell, from `demos/module-4-6-python/`:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Edit `.env` locally, set a throwaway `TOOL_API_KEY`, and leave `SCHEMA_SOURCE=fixture`. The `.env` file is Git-ignored; do not commit it or paste its values into chat. In VS Code, run **Python: Select Interpreter** and choose `demos\module-4-6-python\.venv\Scripts\python.exe`. This ensures Pylance uses the environment where the demo dependencies were installed. The app loads `.env`, not `.env.local`.

The full [Modules 4–6 README](demos/module-4-6-python/README.md) has the API startup command, FastAPI/OpenAPI walkthrough, MCP setup, and troubleshooting steps. Module 6's MCP portion requires a Copilot surface that supports MCP; follow that module's setup during class rather than configuring it in advance.

### Optional: live MySQL comparison

**MySQL is not required to follow the course or complete the core Modules 4–6 labs.** Fixture mode uses synthetic, in-memory metadata. Do not install database tooling unless you want the optional live comparison and your company permits it.

- [MySQL Workbench download](https://dev.mysql.com/downloads/workbench/) — a database client, not the MySQL Server.
- [MySQL Community Server downloads](https://dev.mysql.com/downloads/mysql/) — install a disposable local server if using Workbench for the comparison. The [Windows MySQL Installer](https://dev.mysql.com/downloads/installer/) can install the server and Workbench together.
- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) — an alternate way to run the provided disposable MySQL service; the demo README has the Compose command.
- [Install WSL](https://learn.microsoft.com/windows/wsl/install) — optional Windows component if needed for your Docker Desktop/WSL2 setup; it is not required for fixture mode or the Workbench-with-local-Server route.

Skip MySQL, Workbench, Docker, and WSL if unavailable or blocked by company-device policy. Continue in fixture mode and record live-MySQL verification as not performed. Workbench alone cannot provide a database server.

## Table of contents

### Day 1 — Declarative workspace context and agent design

1. [Introduction to Copilot Multi-Agent Architecture](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-1/)
2. [Rules and Constraints Engineering](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-2/)
3. [Grounding and Prompt Templates](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-3/)

### Day 2 — Python pro-code tool extensibility

4. [The Extensibility Architecture of Copilot](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-4/)
5. [Bridging the Database Context](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-5/)
6. [Hands-On Technical Lab](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-6/)

### Day 3 — Lifecycle management, governance, and capstone

7. [Governance, Licensing, and Resource Allocations](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-7/)
8. [Multi-File Declarative Workflow Orchestration](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-8/)
9. [The Integrated Capstone Project](https://dvwl.github.io/ai4055-multi-agent-development-workflows/exercises/module-9/)

## Contents

- `docs/` — Jekyll course landing page and module exercise pages.
- `demos/` — runnable demos and guided activities organized by module.
- `demos/module-1-python/` — small, dependency-free Python project for Module 1.
- `demos/module-4-6-python/` — shared progressive FastAPI/MySQL/MCP demo (Modules 4–6). It exposes schema metadata; it is not a hosted webhook service or operational-record query API.
- `demos/capstone-python/` — synthetic multi-file starter for Module 9.
- `.github/agents/` — workspace custom-agent examples for VS Code.
- `.github/skills/` — a workspace Agent Skill example.
- `.github/prompts/` — reusable workflow and planning prompts.

The PowerPoint decks, course profile, and other course-authoring reference files are intentionally outside this repository.

## Use the Python demo

Open the repository root in VS Code so the workspace customizations are available. In the integrated terminal, change to `demos/module-1-python/` and run:

```powershell
python -m unittest discover -s tests -v
```

The Module 1 and capstone starters use Python's standard library; no package installation is required. Modules 4–6 document their own dependencies and local MySQL setup.

To see the capstone starter produce output, run its script from the capstone directory:

```powershell
Set-Location demos\capstone-python
python demo.py
```

For Modules 4–6, use the virtual-environment test and API commands in the [demo README](demos/module-4-6-python/README.md). The API is started with `python -m uvicorn`, not by running `main.py` directly.

## GitHub Pages publishing

This repository's Pages site is configured to publish from branch `main` and folder `/ (root)`. The learner-facing home page is [`index.md`](index.md); `README.md` is the repository guide. Module exercise pages under `docs/exercises/` use explicit permalinks.

To change the source, open repository **Settings → Pages → Build and deployment** and select the branch and folder you want. The project-page URLs and links in this README are currently set for `dvwl/ai4055-multi-agent-development-workflows`.

Theme and deployment references: [Just the Docs](https://just-the-docs.github.io/just-the-docs/), [MCP setup in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers), and the [Copilot MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).

## Before using this with learners

- Review the course metadata and all lab instructions for publication.
- Choose and add a repository license if you intend to grant reuse rights. No license is included in this scaffold.

These labs target GitHub Copilot in VS Code. Agent and skill support can differ across Copilot surfaces and versions; verify the setup in the VS Code version used for delivery.
