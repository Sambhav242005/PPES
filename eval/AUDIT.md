# Agent context audit

Baseline upstream commit: `db049c0a5fb5fea576b19aafbe7c5d13ccd97fff`.

[Inventory](inventory.tsv) gives baseline byte counts. [Claim triage](claims.tsv) records line-level classifications for review against that commit. A judgment classification is conservative for ambiguous, illustrative, and adopter-specific text. It is a candidate disposition, with no measured retention benefit implied.

The scan includes every tracked baseline blob. There were no local `SKILL.md` manifests, Cursor rules, standalone specifications, or application code. The skill map links to external skills. Their contents were not part of the treatment.

## Executable checks

`scripts/check_docs.py` checks tracked relative Markdown link paths and code fence closure. `scripts/check_title.py` validates PR-title syntax and allowed types. The [workflow](../.github/workflows/verify.yml) runs the tests and checks docs on PRs and pushes to main, and validates the title on PR events. Local checks passed. Project-specific architecture and release rules still need executable controls in adopting projects.

## Ablation scorecard

| Condition | Attempted | Completed | Median | File-read evidence |
| --- | ---: | ---: | --- | --- |
| A · Full | 3 | 0 | Unavailable | No model session started |
| B · Domain only | 3 | 0 | Unavailable | No model session started |
| C · Minimal root | 3 | 0 | Unavailable | No model session started |

The Codex CLI failed in app-server initialization with a read-only filesystem error. Every transcript was empty. There were no diffs, built artifacts, judge inputs, context-token counts, or model reads to grade. The trial attempts did not establish which text would be opened or useful. No text was deleted on empirical grounds. The root was shortened where checks now enforce syntax and where it duplicated the agent execution standard.

See the [protocol](PROTOCOL.md) and the [mdxcn MDX timeline](AUDIT_TIMELINE.mdx). The timeline uses GraphTimeline syntax for an MDX host with that component registered.
