# AGENTS.md

## Scope and repository map

PPES is a reusable engineering standard for personal projects built by humans and coding agents. This repository contains Markdown standards and Git templates.

- [README.md](README.md) is the contributor-facing entry point.
- [docs/SKILL_MAP.md](docs/SKILL_MAP.md) maps task types to workflows, references, and evidence.
- [docs/PROJECT_LAYOUT.md](docs/PROJECT_LAYOUT.md) defines the reference layout for adopting projects.
- [.github/pull_request_template.md](.github/pull_request_template.md) and [.github/commit-template.txt](.github/commit-template.txt) are the reusable GitHub and Git templates.

This file applies from the root. Check for applicable nested `AGENTS.md` files before working in a subdirectory.

## Before editing

1. Identify the requested outcome and acceptance criteria. Resolve ambiguity when it would change the result.
2. Use the skill map to load the relevant standards. Read the current files and inspect nearby examples before changing them.
3. Check the working tree and preserve unrelated changes. Trace references when moving a file or renaming a command.
4. For a new requirement, identify where an adopter would enforce it and how they would verify that it works.

## Writing and engineering rules

- Put the authoritative rule in its owning standard. Link to that rule from the README, this file, or a template.
- Use imperative instructions, exact paths, and runnable examples where possible. Identify proposed defaults and illustrative commands as such.
- Preserve PPES's root `README.md` and `AGENTS.md` placement and keep shared standards under `docs/`.
- In code examples, use clear names and focused interfaces. Omit redundant inline comments and keep durable design rationale in its owning document.
- Keep a change scoped to its purpose. Update affected templates alongside the rules they implement.
- Preserve required merge checks and deployment boundaries. Keep credentials and private data out of examples and evidence.

## Verification in PPES

Run the applicable commands from the repository root.

| Check | Command or procedure |
| --- | --- |
| Inspect working changes | `git status --short` and `git diff` |
| Check whitespace | `git diff --check` and, for staged changes, `git diff --cached --check` |
| Validate documentation | Follow changed relative links and anchors. Confirm case-sensitive paths and check fenced blocks and tables. |
| Validate templates | Compare changed fields against [Git and GitHub](docs/GIT.md). Run changed executable examples in an appropriate environment when applicable. |
| Review a committed change | `git show --check HEAD` and inspect the changed files at the resulting ref. |

PPES has no application build or test suite. Commands such as `task verify` in [CI/CD](docs/CI_CD.md) describe an interface for adopting projects. Use their actual configured commands when working there.

## Completion and handoff

- Match the result to the acceptance criteria and review the full diff.
- Record commands or manual checks, their results, and the reason for any skipped check. Capture runtime evidence when behavior changes in an adopting project.
- Follow [Git and GitHub](docs/GIT.md) for commits and PRs. Keep verification results and compatibility or rollout details in the PR.
- When a mistake recurs, find its root cause and consider a regression test, type constraint, lint rule, or runtime guard. See [Agent execution](docs/AGENT_EXECUTION_STANDARD.md).
