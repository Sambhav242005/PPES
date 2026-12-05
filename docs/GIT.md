# Git and GitHub standard

Use short-lived branches and focused commits. Write commit subjects as `type(scope): imperative summary`. Scope is optional. Use `feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `build`, or `chore`. Add a body when the reason, migration, or breaking change needs explanation.

Example: `fix(search): handle empty query results`

Use the same subject format for PR titles. State the reason for the change and include exact verification commands and outcomes. Link the issue if there is one. Include screenshots for visible UI changes and migration or rollback instructions when applicable.

GitHub PR template: [pull_request_template.md](../.github/pull_request_template.md).

Enable the local Git commit template from the repository root:

```sh
git config --local commit.template .github/commit-template.txt
```
