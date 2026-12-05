# Testing standard

Trace checks to the [feature brief](PRODUCT_STANDARD.md#feature-brief). See [production engineering patterns](ENGINEERING_PATTERNS.md) for examples of invariant, golden, property-based, and failure-path testing.

This is one of the most important additions. We should not decide what to test after an agent finishes writing code.

**The testing requirements should be defined alongside the feature requirements, before implementation starts.**

### 6.1 Testing hierarchy

Default testing strategy, adjusted according to project risks and architecture.

### 6.2 Types of testing

| Testing type           | What it verifies                        | When                          |
| ---------------------- | --------------------------------------- | ----------------------------- |
| Static analysis        | Code rules and unsafe patterns          | Every change                  |
| Type checking          | Interface and type correctness          | Every change                  |
| Architecture testing   | Module boundaries                       | Every PR                      |
| Unit testing           | Individual functions and components     | Every PR                      |
| Integration testing    | Interaction between components          | Every relevant PR             |
| Contract testing       | API compatibility                       | Interface changes             |
| End-to-end testing     | Complete user workflows                 | Relevant PRs and releases     |
| Regression testing     | Previously discovered bugs              | Every relevant PR             |
| Property-based testing | General behavioral invariants           | Critical algorithms           |
| Mutation testing       | Whether tests detect incorrect behavior | Scheduled / critical modules  |
| Fuzz testing           | Unexpected and malformed inputs         | Security-critical components  |
| Performance testing    | Latency, throughput and resources       | Performance-sensitive changes |
| Load testing           | Expected concurrent usage               | Before major releases         |
| Stress testing         | Behavior beyond expected capacity       | Before major releases         |
| Soak testing           | Memory leaks and long-running stability | Scheduled / release           |
| Security testing       | Vulnerabilities and authorization       | Relevant PRs and releases     |
| Chaos testing          | Recovery from dependency failures       | Distributed systems           |
| Visual testing         | Unintended UI changes                   | UI changes                    |
| Accessibility testing  | Accessible user interaction             | UI changes                    |
| Exploratory testing    | Unexpected real-world behavior          | Releases                      |
| AI evaluation          | Model quality and agent behavior        | Model or prompt changes       |

Not every project requires every testing type. A command-line tool does not need visual regression tests, and a simple local application may not need chaos engineering.

### 6.3 Standard test directory

```
tests/
├── unit/
├── integration/
├── contract/
├── architecture/
├── e2e/
├── regression/
├── security/
├── property/
├── fixtures/
└── conftest.py

benchmarks/
├── latency/
├── throughput/
├── memory/
└── load/

evals/
├── datasets/
├── metrics/
├── baselines/
├── runners/
└── results/
```

Tests, benchmarks and AI evaluations serve different purposes and should remain separate.

| Category   | Question answered                            |
| ---------- | -------------------------------------------- |
| Test       | Does the implementation behave correctly?    |
| Benchmark  | How efficiently does it work?                |
| Evaluation | How well does it solve the intended problem? |

### 6.4 Test design standard

Tests should follow the Arrange–Act–Assert pattern with descriptive names and without redundant comments.

```
def test_expired_token_is_rejected():    token = create_expired_token()    result = authenticate(token)    assert result.is_rejected
```

Every test should have a meaningful assertion, control relevant dependencies and produce reproducible results wherever possible.

Mock external dependencies when testing isolated logic, but use real integrations when verifying actual system behavior.

### 6.5 Standard test coverage policy

Proposed starting targets:

General application logic

**80%**

Core business logic

**90%**

Security-critical logic

**95%**

Proposed line coverage targets, not proof of correctness. Critical requirements must also have explicit behavioral and failure-case coverage.

Do not write meaningless tests just to increase coverage. The pipeline should prevent unexplained coverage regressions and prioritize tests that detect real defects.

## 7. Feature-driven testing

Every feature must have a unique ID, acceptance criteria and an associated testing plan.

For example, consider a feature from GraphSync.

## **FEAT-007 — Concurrent file access**

Requirement: Multiple agents must not modify the same protected file concurrently.

**Acceptance criteria**

Only one agent holds the active write lock. Other agents must wait, retry or receive an explicit conflict response. Abandoned locks must be safely recovered.

**Required tests**

| Test ID  | Scenario                                | Type        |
| -------- | --------------------------------------- | ----------- |
| T-007-01 | Single agent acquires lock              | Unit        |
| T-007-02 | Second agent cannot acquire active lock | Integration |
| T-007-03 | Expired lock recovers safely            | Integration |
| T-007-04 | 100 agents attempt acquisition          | Load        |
| T-007-05 | Agent crashes while holding lock        | Recovery    |
| T-007-06 | Unauthorized agent requests lock        | Security    |
| T-007-07 | Two valid owners never coexist          | Property    |
| T-007-08 | Agent workflow completes after waiting  | End-to-end  |

This creates **requirements traceability**.

No important feature should exist without knowing how we will verify it.

See [architecture correctness properties](ARCHITECTURE_STANDARD.md) for system invariants and [AI evaluation](AI_EVALUATION_STANDARD.md) for model changes.
