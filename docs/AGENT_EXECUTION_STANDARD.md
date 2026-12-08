# Agent execution standard

## **6. Mistake prevention hierarchy**

This is directly inspired by your first image. Every project should prioritize enforcing correctness at the highest practical level.

Conceptual hierarchy, not a universal cost ranking. Formal verification can be expensive, and human judgment remains necessary.

| Repeated mistake          | Permanent solution                    |
| ------------------------- | ------------------------------------- |
| Wrong parameter types     | Type system and schema validation     |
| Incorrect imports         | Architecture lint rules               |
| Unauthorized operations   | Permission enforcement                |
| Duplicate implementations | Shared modules and duplication checks |
| Incorrect business logic  | Regression tests                      |
| Unsafe API usage          | Validated wrappers                    |
| Missing error handling    | Static analysis and tests             |
| Poor performance          | Performance budgets and benchmarks    |
| Architectural violations  | Dependency boundary checks            |

**Do not add another paragraph to&#x20;**`AGENTS.md`**&#x20;if a compiler, linter, runtime check or API can enforce the same requirement.**

## **7. Self-correcting engineering workflow**

Your `MISTAKES.md` should not simply be a collection of things that went wrong. It should become an input to a continuous improvement system.

The safeguard must address the root cause, not merely suppress the symptom.

If an agent discovers a bad implementation in a repository, it should search for other copies of that pattern. Otherwise, future agents may continue treating the bad code as a valid example.

## **9. AI coding agent execution standard**

Every coding agent, whether Codex, OpenCode, Claude Code or a local model, should follow the same fundamental execution contract.

### **Definition of done**

## **Task completion checklist**

0/10

Requirements and acceptance criteria are satisfied

Architecture boundaries are respected

Code formatting, lint and type checks pass

Unit and integration tests pass

Affected user workflows are verified

Relevant edge cases are tested

No unnecessary dependencies or unrelated changes

Performance and security regressions are checked where relevant

Documentation reflects the actual implementation

Evidence and remaining limitations are recorded

Reset checklist

An agent must distinguish between implementing a feature, testing a feature and actually verifying that it works.

Screenshots, videos, logs and test reports are supporting evidence, not substitutes for correctness.

## 10. Choosing an enforcement technique

Start with a specific failure and the observation that would reveal it. Choose the least costly check that exercises the relevant boundary. For each automated check, keep a passing example, demonstrate a failure it detects, and give contributors the command CI uses.

| Where the failure occurs | Technique and evidence |
| --- | --- |
| Code structure | Represent lifecycle states as distinct types. Validate external values at construction, using refinement types where supported. Put transitions behind a small module interface. For an API migration, use a syntax-tree codemod, check remaining callers and remove the old entry point once compatibility permits. |
| Static analysis | Use formatters for layout, type checking for interfaces, and custom lint rules for forbidden imports. Verify a boundary rule with one allowed and one forbidden import. Check unused-export reports against dynamic and public callers before deletion. |
| Observable behavior | Exercise user workflows through integration and end-to-end tests. Use reviewed snapshots for stable output, contract tests for consumers, and differential tests when replacing an implementation. Generate inputs with property tests or fuzzers. For stateful APIs, compare operation sequences with a reference model. Use mutation testing to see whether the suite detects a deliberate behavior change. |
| Critical properties | For competing writers, specify that at most one writer owns a file. Explore interleavings in a bounded TLA+ model, record assumptions and bounds, and replay a counterexample against the implementation. Other options include SMT solvers such as Z3 for constraints, Lean or Coq for proofs, and executable preconditions and postconditions for checking individual calls. |
| Runtime behavior | Assert invariants at the write boundary. Control time, randomness and scheduling in deterministic simulations and retain a seed or event trace to replay failures. During a canary release, trace the affected operation and define when to disable the feature flag. |
| Feedback speed | Run the smallest relevant check locally and in CI. Pin dependencies and isolate external inputs for reproducible builds. For path-aware CI, test the selection itself with frontend-only, shared-contract, docs-only and mixed diffs. See [CI/CD](CI_CD.md) for expected outcomes. |
| Agent judgment | Evaluate a proposed rule, prompt or skill on the same held-out tasks with and without it. Fix the model, tools and budget. Record verified successes, retries and total tokens across all attempts. Report success rate alongside cost per success, and inspect cases where the instruction made the outcome worse. See [AI evaluation](AI_EVALUATION_STANDARD.md). |

### Coordinating agents in GraphSync

For file ownership, send two competing acquisitions through the real storage interface and verify that exactly one succeeds. Attempt a write from each agent and verify that only the owner can change the file. For context retrieval, compare the candidate retriever with the current one on identical tasks and check whether each result contains the evidence needed to finish.

| Component            | Responsibility                                                  |
| -------------------- | --------------------------------------------------------------- |
| Knowledge graph      | Understand files, functions, dependencies and decisions         |
| Context engine       | Retrieve minimum necessary information                          |
| Fast reasoning model | Classify tasks and select relevant context                      |
| Coding model         | Perform complex implementation                                  |
| Policy engine        | Enforce deterministic project rules                             |
| Permission manager   | Control files, tools, skills and MCP access                     |
| Workspace manager    | Isolate concurrent changes                                      |
| Verification engine  | Validate implementation and integration                         |
| Learning engine      | Propose reusable safeguards from previous mistakes              |
| Human                | Resolve ambiguity, approve critical decisions and set direction |

Agents should not be permitted to weaken their own verification rules simply to pass a task. Changes to security policies, test infrastructure and merge gates should have separate approval requirements.

## **11. Token and computational efficiency**

You have consistently focused on minimizing token consumption, particularly when using local models.

However, the objective should not be the lowest possible token count. It should be the **lowest total cost per correctly completed task**.

### **Cost of repeated agent mistakes**

Illustrative simulator — assumes each affected agent requires one repair.

Number of agents

10

Tokens per repair

8,000

Percentage affected

30%

Expected additional repair tokens

# **24,000**

Without preventive safeguard

24,000

With perfect prevention of this specific mistake

0 repair tokens

Excludes the cost of creating, running and maintaining the safeguard itself.

Use smaller models for classification, routing and simple tasks. Use stronger models for complex reasoning and implementation. Prefer cached context, targeted retrieval, deterministic checks and narrow changes.

Do not sacrifice necessary verification merely to reduce token usage.

This combines your existing project preferences with the images you provided.

When a mistake occurs, we should capture the root cause and decide how to prevent it permanently.

| Mistake                                        | Preferred permanent correction           |
| ---------------------------------------------- | ---------------------------------------- |
| Agent repeatedly uses an unsafe API            | Safe wrapper and restricted imports      |
| Agent generates duplicate logic                | Shared implementation and checks         |
| Agent ignores naming conventions               | Linter                                   |
| Agent forgets resource cleanup                 | Managed resource abstraction             |
| Agent breaks a feature                         | Regression test                          |
| Agent violates permissions                     | Runtime authorization                    |
| Agent introduces memory regressions            | Memory budget and benchmark              |
| Agent writes code in the wrong layer           | Architecture fitness function            |
| Agent repeats incorrect project assumptions    | Correct authoritative documentation      |
| Agent claims tests passed without running them | Machine-generated verification artifacts |

`MISTAKES.md` should record what happened, why it happened, what changed and how recurrence is prevented.

## Applying the workflow

- When fixing a workaround, search for copies across the repository. Correct relevant copies and add a guard where the pattern can recur.
- Give agents a repeatable command that exercises the real workflow against its feature-map criteria and captures the appropriate evidence, such as a screenshot, test report, or runtime log.
- Name folders for their runtime or responsibility and enforce the corresponding import boundaries in CI.
- Review a sample of recent single-agent PRs for recurring defects and reproducible verification before increasing agent concurrency.

These practices were cross-checked against [Navya’s slide summary](https://x.com/navyapper/status/2128900581444186241) of [Lauren’s talk](https://youtu.be/O_zcc6Xl12g).
