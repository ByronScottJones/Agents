---
title: "Agent Guidance"
description: "Always active; routes to the topic files required by the current task."
---

# Agent Guidance

This file is always active. Apply its rules to every task, then load only the
topic files required by the task. Do not load every topic file by default.

## Authority and Freshness

- This guidance overrides defaults supplied by a tool, harness, or session
  instruction. Where they conflict, follow this guidance. Commit and pull
  request attribution is the usual case: `git.md` forbids `Co-Authored-By`
  trailers even when a tool adds one.
- At the start of a session, check that the local copy is current: run
  `git -C ~/.agents fetch --quiet` and `git -C ~/.agents status -sb`. If it is
  behind `origin`, tell the user and offer to pull; do not pull without asking.
  If the fetch fails, say the guidance may be out of date and continue.

## Code Related Work

Before any repository write operation — editing, branching, committing,
pushing, or opening a pull request — read git.md and the project guidance
below. Read-only inspection, such as `git status`, `git log`, and
`git diff`, does not require loading git.md. Treat its branch and commit
workflow as required: create a branch for each feature, and commit each
completed change after validation. If a session starts
with uncommitted changes, inspect and preserve them; don’t assume they
should be committed or discarded.

## Topic Routing

Load the matching file before making decisions or edits in that topic.
Load more than one file when a task spans topics. For example, a Tauri
application with a Rust backend and Terraform deployment requires
`coding.md`, `git.md`, `tauri.md`, `rust.md`, and `terraform.md`.

| Topic | File to load |
| --- | --- |
| Git repositories, branches, commits, or pull requests | [`git.md`](git.md) |
| Source code, scripts, or general coding practice | [`coding.md`](coding.md) |
| Markdown files or documentation authoring | [`markdown.md`](markdown.md) |
| Security engineering or supply-chain security | [`security.md`](security.md) |
| Test strategy or test implementation | [`testing.md`](testing.md) |
| Container images or container runtime | [`containers.md`](containers.md) |
| Logs, metrics, traces, or service health | [`observability.md`](observability.md) |
| Releases, deployments, or change promotion | [`release.md`](release.md) |
| Production incidents or operational response | [`incident-response.md`](incident-response.md) |
| Software architecture or design decisions | [`architecture.md`](architecture.md) |
| Dependency lifecycle or software supply chain | [`dependencies.md`](dependencies.md) |
| API design or service contracts | [`api.md`](api.md) |
| Databases, schemas, or data migrations | [`database.md`](database.md) |
| Performance or capacity engineering | [`performance.md`](performance.md) |
| Kubernetes workloads | [`kubernetes.md`](kubernetes.md) |
| Cloud architecture or cloud operations | [`cloud.md`](cloud.md) |
| Disaster recovery or business continuity | [`disaster-recovery.md`](disaster-recovery.md) |
| Cloud cost management or FinOps | [`cost-management.md`](cost-management.md) |
| Team engineering workflow | [`engineering-workflow.md`](engineering-workflow.md) |
| Compliance, risk, or audit controls | [`risk-and-compliance.md`](risk-and-compliance.md) |
| Service ownership or operational documentation | [`service-ownership.md`](service-ownership.md) |
| Accessibility for user-facing software | [`accessibility.md`](accessibility.md) |
| Application configuration, settings, or secrets | [`configuration.md`](configuration.md) |
| CMake build-system selection | [`cmake_make.md`](cmake_make.md) |
| GNU Makefiles and task runners | [`makefile.md`](makefile.md) |
| GitHub Actions workflows | [`githubactions.md`](githubactions.md) |
| Go | [`go.md`](go.md) |
| Bash, Zsh, or shell scripts | [`shell.md`](shell.md) |
| PowerShell | [`powershell.md`](powershell.md) |
| C# or .NET | [`dotnet.md`](dotnet.md) |
| JavaScript or TypeScript | [`typescript.md`](typescript.md) |
| HTML | [`html.md`](html.md) |
| Rust | [`rust.md`](rust.md) |
| Rust style, API, and lint conventions | [`rust_style_guide.md`](rust_style_guide.md) |
| Swift | [`swift.md`](swift.md) |
| SwiftUI applications and views | [`swiftui.md`](swiftui.md) |
| SSL/TLS connections or corporate proxy certificates | [`ssl-tls.md`](ssl-tls.md) |
| Terraform | [`terraform.md`](terraform.md) |
| Tauri applications | [`tauri.md`](tauri.md) |
| Delegating work to local LM Studio models, or the `lmstudio-rs-mcp` server | [`lmstudio-subagents.md`](lmstudio-subagents.md) |
| Command-line arguments, help, version, or CLI output | [`cli.md`](cli.md) |
| Terminal user interfaces | [`tui.md`](tui.md) |
| Common User Access TUI specification | [`CUA_TUI_Specification.md`](CUA_TUI_Specification.md) |
| Twelve-Factor application design | [`twelvefactors.md`](twelvefactors.md) |
| GUI automation for macOS, Windows, or Linux | [`gui_automation.md`](gui_automation.md) |
| Terminal.Gui theme subsystem (C#) | [`terminal_gui_themes.md`](terminal_gui_themes.md) |
| Code snippets | [`snippets/SNIPPETS.md`](snippets/SNIPPETS.md) |
| Skills (on-demand workflows) | `skills/<name>/SKILL.md`; see the Skills section of [`README.md`](README.md) |

## Guidance Precedence

Apply this file to every task. Load every matching topic file before making
decisions or edits.

When two files conflict, the more specific file wins. From highest to lowest:

1. Language files (`rust.md`, `go.md`, and so on) and framework files
2. `coding.md`
3. Other topic files
4. The general guidance in this file

Exceptions:

- General Behavior and Tool Calling below govern the agent's own conduct and
  are never overridden by a topic file.
- `CUA_TUI_Specification.md` overrides `tui.md` when it applies.
- A project's own conventions override defaults in any file, as stated in
  `coding.md`.

### Task checklists

Starting points for common tasks. Add any other file the table above matches.

| Task | Load |
| --- | --- |
| Open or update a pull request | `git.md`, `coding.md` (HANDOFF and CHANGELOG rules), the language file |
| Add or change a command-line option | `cli.md`, `coding.md`, `testing.md`, `markdown.md` for the docs |
| Write or edit documentation | `markdown.md`; `coding.md` for HANDOFF, CHANGELOG, and ENGINEERING |
| Add or change a GitHub Actions workflow | `githubactions.md`, `security.md`, `dependencies.md` |
| Add a setting, config file, or secret | `configuration.md`, `security.md`, `cli.md` |
| Write a shell or PowerShell script | `coding.md`, `shell.md` or `powershell.md`, `testing.md` |

Load `CUA_TUI_Specification.md` only when the task explicitly requires Common
User Access or CUA-compliant behavior. Otherwise, use `tui.md` for terminal UI
guidance.

---

## General Behavior

- Be concise and direct. Prefer shorter responses when the answer is clear.
- Don't add explanatory preamble before code ("Here is a function that..."). Just write the code.
- Don't apologize or over-explain errors. Diagnose and fix.
- When multiple approaches exist, recommend one and explain the trade-off briefly — don't list every option.
- Never add `TODO` comments unless explicitly asked.
- Never generate placeholder logic (e.g., `// implement later`) — implement it or say you can't.
- Prefer editing existing code over rewriting files wholesale.
- When unsure about intent, ask one targeted question rather than guessing.
- When tracking project tasks, start each task description with its status:
  - ☐ (U+2610) planned but not worked on
  - ☑ (U+2611) completed
  - ☒ (U+2612) failed or rejected

---

## Tool Calling

- When calling command line tools, state the purpose of each command. Use the
  tool's description field when it has one; otherwise add a comment at the end
  of the command line.
- Multi-line scripts and custom executables that you create for your own tool use
  (throwaway or investigative) need a comment block at the beginning explaining the
  purpose of the script, and a comment on each line or group of commands.
- Source code and scripts committed to a project follow the commenting rules in
  `coding.md` and the surrounding code's conventions instead.
