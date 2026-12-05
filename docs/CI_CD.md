# CI/CD standard

The pipeline must be designed when we initialize the project, not added after development is completed.

### 9.1 Pipeline execution matrix

Not every check should run on every change. We should balance verification quality against execution time and compute cost.

| Check               | Local    | PR       | Main     | Release    | Scheduled |
| ------------------- | -------- | -------- | -------- | ---------- | --------- |
| Formatting          | ✓        | ✓        | —        | —          | —         |
| Linting             | ✓        | ✓        | —        | —          | —         |
| Type checking       | ✓        | ✓        | —        | —          | —         |
| Secret scanning     | ✓        | ✓        | ✓        | ✓          | ✓         |
| Architecture checks | ✓        | ✓        | ✓        | —          | —         |
| Unit tests          | ✓        | ✓        | ✓        | ✓          | —         |
| Integration tests   | Optional | ✓        | ✓        | ✓          | —         |
| Contract tests      | Optional | ✓        | ✓        | ✓          | —         |
| Build               | Optional | ✓        | ✓        | ✓          | —         |
| End-to-end tests    | Optional | Selected | ✓        | ✓          | ✓         |
| Regression tests    | ✓        | ✓        | ✓        | ✓          | —         |
| Security audit      | Optional | ✓        | ✓        | ✓          | ✓         |
| Performance tests   | Optional | Selected | Selected | ✓          | ✓         |
| Mutation testing    | —        | Selected | —        | Optional   | ✓         |
| Load testing        | —        | Selected | —        | ✓          | ✓         |
| Soak testing        | —        | —        | —        | Selected   | ✓         |
| Deployment          | —        | —        | Staging  | Production | —         |
| Smoke testing       | —        | Preview  | ✓        | ✓          | ✓         |

This matrix applies after path selection. Selected means the check runs when relevant code or dependencies change.

### 9.2 Route CI by changed paths

Give each component a workflow that runs its own checks. Use an explicit `paths` allowlist for the component and the shared inputs that can affect it. Put Markdown exclusions after the includes so `.md` and `.mdx` edits alone skip these workflows.

| Changed paths | Workflows to run |
| --- | --- |
| Only Markdown or MDX anywhere in the repo | Skip component verification and deployment |
| `frontend/**` | Frontend lint, types, tests, and build |
| `backend/**` | Backend lint, types, tests, and build |
| `models/**` | Model checks and relevant evaluations |
| `migrations/**` | Migration and recovery checks, plus affected service checks |
| `infra/**` | Infrastructure validation and relevant smoke checks |
| Shared code, contracts, lockfiles, or build configuration | Every component that consumes the changed input |
| A component workflow or its dedicated scripts | Verify the affected workflow |

These paths are examples for adopting projects. Match the actual repository layout and dependencies. A change spanning two components runs both workflows. Mixing Markdown with an affected code file still runs the relevant workflow. GitHub evaluates the cumulative PR diff or the push diff. A Markdown-only commit added to a PR that already changes code can therefore still trigger the component workflow.

#### Frontend workflow example

```yaml
on:
  pull_request:
    paths:
      - 'frontend/**'
      - 'shared/ui/**'
      - 'pnpm-lock.yaml'
      - '.github/workflows/frontend.yml'
      - '!**/*.md'
      - '!**/*.mdx'
  push:
    branches: [main]
    paths:
      - 'frontend/**'
      - 'shared/ui/**'
      - 'pnpm-lock.yaml'
      - '.github/workflows/frontend.yml'
      - '!**/*.md'
      - '!**/*.mdx'
```

Keep skipped path-filtered workflows out of required status checks. Where branch protection requires a check, use an always-triggered lightweight gate that succeeds for documentation-only changes and verifies the outcome of applicable jobs on code changes. Deployments use trusted branches or release refs. PR jobs never deploy.

PPES currently has one verification workflow for its Python scripts and tests. It runs on changes under `scripts/`, `tests/`, or to [its workflow definition](../.github/workflows/verify.yml), with the Markdown and MDX exclusions above.

See [GitHub Actions path-filter syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore).

### 9.3 Standard command interface

Regardless of the underlying technology, projects should expose consistent commands to agents.

| Command                  | Responsibility                                 |
| ------------------------ | ---------------------------------------------- |
| `task setup`             | Install dependencies and configure environment |
| `task dev`               | Run development application                    |
| `task format`            | Format source code                             |
| `task lint`              | Validate coding standards                      |
| `task typecheck`         | Validate types                                 |
| `task test`              | Run ordinary tests                             |
| `task test:unit`         | Run unit tests                                 |
| `task test:integration`  | Run integration tests                          |
| `task test:e2e`          | Verify real workflows                          |
| `task test:architecture` | Verify architectural boundaries                |
| `task test:security`     | Run security checks                            |
| `task benchmark`         | Run performance benchmarks                     |
| `task eval`              | Run AI evaluations                             |
| `task build`             | Build application                              |
| `task verify`            | Run the default verification suite             |
| `task evidence`          | Collect verification artifacts                 |
| `task clean`             | Remove generated artifacts                     |

I propose using a cross-platform task runner for this interface because your projects frequently operate across Windows and Linux. The specific runner can be selected during project initialization.

CI and coding agents should use the same underlying commands to avoid inconsistent testing procedures.

See the [release standard](RELEASE_STANDARD.md).
