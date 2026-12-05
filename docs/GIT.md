# Git and GitHub standard

We should use a standardized Git workflow across your projects.

### 4.1 Branch naming

| Branch              | Purpose                             |
| ------------------- | ----------------------------------- |
| `main`              | Stable, protected code              |
| `feat/<name>`       | New functionality                   |
| `fix/<name>`        | Bug correction                      |
| `refactor/<name>`   | Internal improvements               |
| `perf/<name>`       | Performance optimization            |
| `docs/<name>`       | Documentation                       |
| `test/<name>`       | Testing improvements                |
| `research/<name>`   | Research and experiments            |
| `ci/<name>`         | Pipeline changes                    |
| `security/<name>`   | Security improvements               |
| `release/<version>` | Release preparation, when necessary |

Prefer short-lived feature branches. A permanent `develop` branch should only exist if the release process requires one.

Each coding agent should work in an isolated branch or Git worktree when multiple agents are working simultaneously.

### 4.2 Conventional commits

Commit messages should follow the Conventional Commits format.

```
<type>(<scope>): <description>
```

| Type       | Purpose                                          |
| ---------- | ------------------------------------------------ |
| `feat`     | New functionality                                |
| `fix`      | Bug correction                                   |
| `refactor` | Internal restructuring                           |
| `perf`     | Performance improvement                          |
| `test`     | Test changes                                     |
| `docs`     | Documentation                                    |
| `ci`       | CI/CD changes                                    |
| `build`    | Build configuration                              |
| `chore`    | Maintenance                                      |
| `style`    | Formatting without behavior changes              |
| `revert`   | Revert previous changes                          |
| `research` | Research experiments, project-specific extension |

Examples:

```
feat(context): implement graph-based retrieval
fix(auth): reject expired access tokens
perf(inference): reduce KV cache allocations
test(api): cover invalid request payloads
ci(pipeline): enforce architecture boundaries
docs(spec): define agent permission requirements
```

Breaking changes must be explicitly identified:

```
feat(api)!: replace legacy task execution endpoint

BREAKING CHANGE: Clients must use the new task schema.
```

### 4.3 Commit message template

# \<type>(\<scope>): \<imperative description>

# &#x20;

# What changed?

# Explain the logical change when necessary.

# &#x20;

# Why was it changed?

# Explain the reason, not the implementation details.

# &#x20;

# Verification:

# Record relevant tests or benchmark results.

# &#x20;

# References:

# Related issue, feature ID or decision ID.

# &#x20;

# BREAKING CHANGE:

# Include only when applicable.

Save this as `.github/commit-template.txt` and configure Git:

```
git config commit.template .github/commit-template.txt
```

Commit-message validation should also run in CI because local Git hooks alone can be bypassed.

### 4.4 Commit rules

Each commit should represent one logical change. Commits should be understandable, reversible and free from unrelated formatting changes.

Agents should never commit credentials, local environment files, large model weights, caches, personal data or temporary debugging artifacts.

## **PR merge policy**

| Change                        | Required approval                   |
| ----------------------------- | ----------------------------------- |
| Documentation only            | Automated checks may be sufficient  |
| Ordinary features             | Required checks and review policy   |
| Bug fixes                     | Regression test and required checks |
| Performance changes           | Benchmark evidence                  |
| Database migrations           | Migration and recovery verification |
| Authentication changes        | Human security review               |
| CI/CD modifications           | Maintainer review                   |
| Agent permission changes      | Human approval                      |
| Changes to verification rules | Independent review                  |

No agent should be able to modify a failing test, disable the associated CI check and approve its own PR.

Use the [pull request template](../.github/pull_request_template.md) and record verification before review.
