# Production engineering patterns

Choose patterns that address a concrete risk. In an agent brief, state the intended behaviour and the evidence that would establish it. Encode repeatable requirements in interfaces, tests, or automated checks where practical.

| Pattern | Implementation and verification |
| --- | --- |
| Idempotency | Make retries of the same operation safe. For payment creation, return the recorded outcome for the same key and payload and reject key reuse with a different payload. Exercise concurrent duplicates and a retry after a successful charge with a lost response. |
| Invariant | State a property that must hold across valid state transitions. Test the transitions and model-check critical concurrency where appropriate. |
| Tracer bullet | Build the thinnest working path through the actual layers. Prove the path with an end-to-end smoke test before extending it. |
| Deep module | Put substantial behaviour behind a small, stable public interface. Verify outcomes at that boundary. |
| Seam | Make an external dependency replaceable at a clear interface. Use a fake to exercise application behaviour and a separate integration check for the real adapter. |
| Guard clause | Reject invalid inputs or unmet preconditions early. Test the early exits and the valid path. |
| Blast radius | Limit the affected behaviour, dependencies, and deployment scope. Identify what can fail and verify the affected boundaries. |
| Feature flag | Place a risky new path behind an off-by-default flag where suitable. Test both states and confirm the old path still works when the flag is off. |
| Backoff with jitter | Retry eligible transient failures within a fixed budget. Increase delays and randomize timing. Test the cap, retry eligibility, and exhaustion using controlled time and randomness. |
| Golden test | Record reviewed, known-good output before a refactor. Compare future output and review intentional fixture changes. |
| Single source of truth | Assign one authoritative owner for shared facts such as prices. Derive other views and verify that changes propagate. |
| Property-based test | Generate inputs and assert broad properties. A sort should preserve the input multiset and return elements in order. Save failing examples for regression checks. |

See [architecture](ARCHITECTURE_STANDARD.md), [testing](TESTING.md), and [CI/CD](CI_CD.md) for how to apply these patterns.

Source for the engineering vocabulary [Vineer’s production engineering cards](https://x.com/vineerpasam/status/2128536866387636702).
