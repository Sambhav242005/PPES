# Coding standard

- Use descriptive names and explicit interfaces. Keep functions focused and follow the project's established module boundaries.
- Omit explanatory inline comments by default. Use names, types, tests, and structure to express intent. Keep required license headers and tooling directives. Put design rationale in `docs/`.
- Reuse existing code that already satisfies the requirement. Avoid unrelated refactors and formatting churn.
- Validate untrusted input at boundaries and handle failures explicitly. Test the observable result through the normal entry point.
- Keep credentials out of source, fixtures, logs, and screenshots. Document required configuration with safe example values.
- Use the repository's pinned formatter, linter, type checker, and dependency lockfiles where applicable.
