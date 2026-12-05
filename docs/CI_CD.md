# CI/CD standard

| Event | Expected behavior |
| --- | --- |
| Pull request | Run applicable formatting, lint, type, test, and build checks. Keep production credentials out of PR jobs. |
| Docs-only pull request | Run docs checks and skip deployment. Keep any required aggregate check reportable even if individual jobs skip. |
| Default branch update | Run applicable validation and produce a versioned artifact when the project ships one. |
| Release | Deploy a validated artifact from a trusted ref to the configured environment. Run smoke checks and record the deployed version. |
| Failed deployment | Stop promotion and restore the previous known-good artifact or follow the project's documented recovery procedure. |

Require applicable CI checks before merge. Document any repository-specific bypass and when it may be used. Keep deploy permissions scoped to deployment jobs. Each project records actual workflow names, triggers, commands, environments, and recovery steps here.
