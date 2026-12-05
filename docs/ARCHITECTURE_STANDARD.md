# Architecture standard

See [production engineering patterns](ENGINEERING_PATTERNS.md) for concrete application of invariants, module boundaries, safe retries, and end-to-end tracer bullets.

## **4. Architecture engineering standard**

### **4.1 Deterministic core, intelligent edges**

AI should not be responsible for operations that traditional software can perform more reliably.

| Use AI for                     | Use deterministic software for |
| ------------------------------ | ------------------------------ |
| Natural language understanding | Authentication                 |
| Semantic search                | Authorization                  |
| Planning                       | Task scheduling                |
| Complex reasoning              | State management               |
| Content generation             | Database transactions          |
| Ambiguous classification       | Data validation                |
| Finding potential bugs         | Enforcing known rules          |
| Selecting relevant context     | File locking                   |

### **4.2 Deep modules and clear boundaries**

Prefer modules that hide complex implementation behind small, understandable interfaces. Avoid hundreds of tiny abstractions that make the system harder to navigate.

Start with a modular monolith when suitable. Introduce microservices, distributed systems or additional agents only when requirements justify them.

### **4.3 Make invalid states unrepresentable**

Instead of telling coding agents not to perform invalid operations, design interfaces that prevent them.

For example:

```
# Weak APIdef deploy(project, approved=False):    ...
```

A coding agent could mistakenly pass `approved=True`.

A stronger design would be:

```
# Approval is issued by a trusted authorization service.def deploy(release: ApprovedRelease):    verify_approval(release)    ...
```

The trusted service must validate the approval at execution time. A Python type annotation by itself is not a security boundary.

## 3. Architecture enforcement standard

The repository itself should prevent agents from implementing code in the wrong places.

For projects using this architecture:

| Rule                                               | Enforcement            |
| -------------------------------------------------- | ---------------------- |
| Domain must not import UI code                     | Import boundary checks |
| Domain must not depend on database implementations | Architecture tests     |
| UI must not access the database directly           | Restricted imports     |
| External APIs require validated adapters           | Interface enforcement  |
| AI output must be validated before execution       | Runtime schemas        |
| Authentication must use approved services          | API restrictions       |
| Dangerous operations require authorization         | Permission checks      |

If an agent violates an architectural boundary, the CI pipeline should fail with an actionable error.

For example:

```
ARCH-003: Forbidden dependency

Source: frontend/features/users.ts
Target: backend/infrastructure/database

Reason:
Presentation code cannot access database implementations.

Resolution:
Use the public user-service API.
```

The error itself provides the agent with the relevant correction without requiring it to read a large document.

## 8. Engineering correctness properties

We should also define system-level properties that are more meaningful than individual test cases.

These connect directly with the concepts of liveness, deadlock freedom and linearizability that you previously explored.

| Property         | What we must verify                                                                     |
| ---------------- | --------------------------------------------------------------------------------------- |
| Safety           | Invalid or dangerous states do not occur.                                               |
| Liveness         | Valid operations eventually make progress under stated conditions.                      |
| Deadlock freedom | Components do not permanently block each other.                                         |
| Idempotency      | Repeating an operation does not introduce unintended effects.                           |
| Atomicity        | An operation completes entirely or does not take effect.                                |
| Linearizability  | Concurrent operations appear to occur atomically in an order consistent with real time. |
| Consistency      | Required system invariants remain valid.                                                |
| Isolation        | Concurrent tasks do not unintentionally interfere.                                      |
| Durability       | Committed data survives supported failures.                                             |
| Determinism      | Identical controlled inputs produce identical results.                                  |
| Fault tolerance  | Supported failures do not cause unacceptable system failure.                            |
| Recoverability   | The system can return to a valid operating state.                                       |
| Boundedness      | Memory, queues and other resources remain controlled.                                   |
| Least privilege  | Components receive only necessary permissions.                                          |

These should become architecture requirements when applicable.

For complex concurrency systems, we can use formal modeling tools such as TLA+ in addition to ordinary tests.
