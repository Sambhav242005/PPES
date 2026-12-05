# Release standard

Continuous delivery and continuous deployment should be treated separately. Passing CI makes a change eligible for release; it does not automatically make it safe to deploy everywhere.

Use the same verified build artifact for staging and production where practical.

## **Versioning standard**

Use Semantic Versioning where the project exposes a versioned public interface.

Example version: `2.4.1`. MAJOR denotes breaking changes, MINOR compatible features, and PATCH compatible fixes.

Each release should contain release notes, the source commit identifier, build artifacts, verification results, known limitations, migration instructions and rollback information where applicable.

## **13. Scaling and autonomous release standard**

I agree with the progression described in your images, with one additional condition: scaling a reliable single-agent workflow still requires concurrency and integration safeguards.

Autonomous releases should begin with agents detecting bugs and filing issues. Progress to automated fix PRs, then restricted auto-merging only for well-understood, low-risk changes.

Security-sensitive changes, destructive database operations and critical infrastructure changes should remain subject to explicit approval.
