# Testing standard

Choose tests by the behavior and boundary changed. For a bug fix, reproduce the bug with the smallest useful regression test and verify the fix through the affected entry point.

| Change | What to test | How to test |
| --- | --- | --- |
| Business logic | Normal, boundary, and invalid inputs | Unit tests with fixed inputs and expected outputs |
| API or database | Contract, permissions, persistence, and failure handling | Integration tests with a disposable service or database |
| UI | Main flow, empty and error states, keyboard interaction where relevant | Component tests plus a browser smoke test for the affected flow |
| Migration | Fresh install and upgrade with representative existing data | Apply to disposable databases and verify post-migration state |
| AI behavior | Quality regressions and failure cases | Run a fixed evaluation set against a recorded baseline and compare named metrics |
| Delivery or config | Build, startup, and critical health checks | Run the build and smoke-test the configured service |
| Docs | Links, examples, and changed commands | Check links and run applicable examples |

Each adopting project records exact commands, prerequisites, environment variables, and fixtures for targeted tests and the full required suite. Run targeted checks while developing and the applicable CI-equivalent checks before review. Record commands, outcomes, and skipped checks in the PR.
