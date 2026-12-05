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

Selected means the check runs when relevant code or dependencies change.

### 9.2 Change-aware CI

For example:

### Change-aware check selection

| Changed area | Example checks |
| --- | --- |
| Docs | Links, runnable examples where applicable |
| Backend | Lint, types, architecture, unit, integration, contracts and build |
| Frontend | Lint, types, unit, build and affected browser workflows |
| AI or model | Evals, compatibility and resource benchmarks |
| Database | Migration, integration and recovery |
| Infrastructure | Configuration validation, build and staging smoke checks |

Run applicable secret checks and preserve a required aggregate status even when individual jobs skip. Deployments use trusted branches or release refs. PR jobs never deploy and preview smoke checks apply only where an authorized preview already exists.

Documentation-only PRs should skip unnecessary builds and deployment, consistent with the CI approach you previously wanted for your Major Project.

However, changes to executable documentation examples, dependency configuration, contracts or shared CI scripts may require broader checks. When impact cannot be determined confidently, run the full verification suite.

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
