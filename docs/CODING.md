# Coding standard

Since most implementation will be performed by coding agents, our coding standard should prioritize **self-explanatory code, enforceable boundaries, predictable behavior and minimal unnecessary context**.

### 2.1 Self-documenting code — no unnecessary comments

Code should explain itself through naming, types, structure and interfaces.

&#x20;Avoid

```
# Check if user is adminif u.r == "admin":    # Delete user    d(u.id)
```

&#x20;Prefer

```
if user.is_admin:    delete_user(user.id)
```

Our comment policy should be:

| Comment type                        | Policy                                      |
| ----------------------------------- | ------------------------------------------- |
| Explaining obvious code             | Prohibited                                  |
| Repeating function names            | Prohibited                                  |
| AI-generated explanatory paragraphs | Prohibited                                  |
| Commented-out code                  | Prohibited                                  |
| Old implementation history          | Use Git                                     |
| TODO comments                       | Use `TODO.md` or GitHub issues              |
| Architecture explanations           | Use `docs/architecture/`                    |
| Non-obvious mathematical reasoning  | Permitted when necessary                    |
| External compatibility constraints  | Permitted when necessary                    |
| Public API docstrings               | Only when they communicate useful contracts |
| Required license notices            | Permitted                                   |

I recommend against banning absolutely every comment. Some mathematical implementations, security invariants and hardware-specific workarounds cannot be understood from naming alone.

The default should be **zero redundant comments**, with justified exceptions rather than a blanket prohibition.

### 2.2 Naming conventions

| Element               | Convention             | Example                     |
| --------------------- | ---------------------- | --------------------------- |
| Python variables      | snake_case             | `available_memory`          |
| Python functions      | snake_case             | `calculate_latency()`       |
| Python classes        | PascalCase             | `ContextManager`            |
| TypeScript variables  | camelCase              | `availableMemory`           |
| React components      | PascalCase             | `AgentDashboard`            |
| Constants             | UPPER_SNAKE_CASE       | `MAX_RETRY_COUNT`           |
| Documentation         | UPPER_SNAKE_CASE       | `FEATURE_MAP.md`            |
| Git branches          | kebab-case with prefix | `feat/context-engine`       |
| Environment variables | UPPER_SNAKE_CASE       | `DATABASE_URL`              |
| Boolean variables     | Predicate names        | `is_verified`, `has_access` |

Avoid generic names such as `data`, `temp`, `utils`, `helper`, `manager` and `process` when a more specific name can communicate the responsibility.

### 2.3 General coding rules

| ID       | Rule                                      | Enforcement              |
| -------- | ----------------------------------------- | ------------------------ |
| CODE-001 | No unused imports or variables            | Linter                   |
| CODE-002 | No commented-out implementations          | Review / static analysis |
| CODE-003 | No hardcoded credentials                  | Secret scanner           |
| CODE-004 | No unnecessary dependencies               | Dependency review        |
| CODE-005 | No unexplained magic numbers              | Linter / review          |
| CODE-006 | No silent exception handling              | Linter / tests           |
| CODE-007 | No duplicated business logic              | Analysis / review        |
| CODE-008 | Explicit types at public boundaries       | Type checker             |
| CODE-009 | Validate external input                   | Schema validation        |
| CODE-010 | No circular architectural dependencies    | Import analysis          |
| CODE-011 | No unbounded retries                      | Runtime policies         |
| CODE-012 | No unbounded resource consumption         | Runtime limits           |
| CODE-013 | No temporary workarounds without tracking | Review                   |
| CODE-014 | No unrelated modifications                | PR scope review          |
| CODE-015 | No fabricated or hardcoded test results   | Verification             |
| CODE-016 | No weakening tests to pass implementation | Protected review         |
| CODE-017 | No unnecessary abstractions               | Architecture review      |
| CODE-018 | No redundant comments                     | Lint / review            |
| CODE-019 | Explicit ownership of state               | Architecture checks      |
| CODE-020 | Proper resource cleanup                   | Tests / static analysis  |

### 2.4 Proposed default complexity budgets

These should act as indicators that something may need refactoring, rather than forcing agents to split otherwise understandable implementations.

| Metric                | Preferred threshold | Review threshold |
| --------------------- | ------------------- | ---------------- |
| Function length       | 50 lines            | 100 lines        |
| Source file length    | 300 lines           | 500 lines        |
| Cyclomatic complexity | 10                  | 15               |
| Function parameters   | 5                   | 8                |
| Nesting depth         | 3                   | 5                |

Generated files, migrations, declarative configuration and specialized algorithms can have documented exceptions.

### 2.5 Standard engineering tools

Based on your usual Python and TypeScript stack:

| Responsibility      | Python           | TypeScript / React     |
| ------------------- | ---------------- | ---------------------- |
| Formatting          | Ruff             | Prettier or Biome      |
| Linting             | Ruff             | ESLint or Biome        |
| Type checking       | Pyright or mypy  | TypeScript             |
| Runtime validation  | Pydantic         | Zod                    |
| Unit testing        | pytest           | Vitest                 |
| Property testing    | Hypothesis       | fast-check             |
| Integration testing | pytest           | Vitest                 |
| Browser testing     | Playwright       | Playwright             |
| Security analysis   | Bandit           | ESLint security rules  |
| Dependency auditing | pip-audit        | npm audit              |
| Import boundaries   | Import Linter    | dependency-cruiser     |
| Performance testing | pytest-benchmark | k6 / custom benchmarks |

Projects should select one tool for each responsibility where practical, not install every alternative.
