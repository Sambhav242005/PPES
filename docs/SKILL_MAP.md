# PPES skill map

Use this map to choose the smallest set of workflows and references needed for a task. The entries describe reusable procedures. They can be followed manually or implemented as agent skills when a project has a repeatable workflow worth packaging.

## Choose a workflow

| Task or trigger | Workflow and reference | Expected evidence |
| --- | --- | --- |
| Explore an idea or start a project | Define the problem and constraints, compare alternatives, and test the hardest assumption. See [Collaboration](COLLABORATION_STANDARD.md), [Project standard](PROJECT_STANDARD.md), and [Layout](PROJECT_LAYOUT.md). | Problem statement, feasibility evidence, decision, and initial acceptance criteria |
| Change interfaces, data flow, or module ownership | Map boundaries, check dependents, and specify invariants. See [Architecture](ARCHITECTURE_STANDARD.md). | Updated contracts or decision record and an enforceable boundary check where applicable |
| Implement or fix behavior | Read neighboring code, make the scoped change, and verify through the affected entry point. See [Coding](CODING.md) and [Testing](TESTING.md). | Focused diff, test results, and a regression test when warranted |
| Design or improve verification | Map acceptance criteria to appropriate tests and select negative and boundary cases. See [Testing](TESTING.md). | Feature-to-test mapping, commands, and results |
| Review a diff or prepare a PR | Check compatibility, scope, risk, and verification evidence. See [Git](GIT.md) and the [PR template](../.github/pull_request_template.md). | Actionable findings or a PR with test evidence and known limitations |
| Change CI or release behavior | Check triggers, permissions, required checks, smoke tests, and recovery. See [CI/CD](CI_CD.md) and [Release](RELEASE_STANDARD.md). | Expected event outcomes, verification results, and recovery steps when applicable |
| Change authentication, permissions, or data handling | Review trust boundaries, access checks, and sensitive-data handling. See [Security](SECURITY_STANDARD.md). | Verified allowed and denied behavior plus any required review |
| Evaluate an AI or retrieval change | Fix the dataset, baseline, configuration, and evaluation method before comparing. See [AI evaluation](AI_EVALUATION_STANDARD.md). | Reproducible configuration, metric deltas, and limitations |
| Investigate latency, cost, or memory | Measure the same workload under comparable conditions. See [Performance](PERFORMANCE_STANDARD.md). | Baseline, changed measurement, hardware, workload, and commands |
| Prevent a recurring agent mistake or scale execution | Identify the root cause, check for copies, add a guard, and verify it before scaling. See [Agent execution](AGENT_EXECUTION_STANDARD.md). | Root cause, prevention mechanism, and proof it catches recurrence |

## Skill references

| Skill | Use when | Expected evidence |
| --- | --- | --- |
| [Cloudflare `security-audit`](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/SKILL.md) | Review authorized source code or configuration for defensive security issues. Use the source-review guidance for authentication, authorization, trust boundaries, secrets, and unsafe defaults. | Prioritized findings with source locations, impact, remediation, and defensive verification |
| [`diagram-design`](https://github.com/cathrynlavery/diagram-design) | Create a reviewable architecture, data-flow, sequence, or state diagram when the relationships matter. Use the installed variant that matches the requested output. | Diagram source or rendered artifact checked against the current architecture, contracts, and behavior |
| [`babysit-pr`](https://www.skills.sh/openai/codex/babysit-pr) | When asked to monitor an open PR, follow review feedback, CI, and mergeability until the PR closes, merges, or needs user input. Apply fixes and retries within the requested scope. | Final PR state or blocker, with relevant check results and pending review items |
| [`mdxcn`](https://www.mdxcn.dev/agents) | Present audit milestones or measured results with a documentation component suited to the target renderer. | Editable MDX figure or plain-Markdown equivalent with figures traceable to the report |
| [pstack `/statechart`](https://x.com/poteto/status/2115880102601101414) + [`/create-formal-verification-skill`](https://x.com/poteto/status/2113398433977659654) | Model stateful or concurrent behavior when invalid transitions, races, deadlocks, or recovery failures matter. Draw the statechart, specify the critical properties, and check the model with an appropriate tool such as TLA+ and TLC. | Statechart, model assumptions, properties and checker results, plus implementation regression tests for confirmed counterexamples. Candidate workflow for context ablation. |
| [`impeccable` upstream](https://github.com/pbakaus/impeccable) | Critique or refine an existing interface. See the personal copy below. | Design findings or before-and-after evidence |
| [`ui-ux-pro-max`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Establish a design direction, including typography, color, and layout. | Design-system proposal or implementation checked against product requirements |
| [`agent-browser`](https://www.skills.sh/vercel-labs/agent-browser/agent-browser) | Exercise an authorized browser workflow for UI smoke testing or reproduce an interaction issue. | Observed results with screenshots or accessibility snapshots when useful |
| [`triage`](https://www.skills.sh/mattpocock/skills/triage) | Assess issue reports, identify missing information, and determine readiness for implementation. | Reproduction status, priority, and issue brief or next action |
| [`domain-modeling`](https://www.skills.sh/mattpocock/skills/domain-modeling) | Refine domain terminology, boundaries, and rules. Pair with `grill-with-docs` when useful. | Agreed vocabulary, edge cases, and decisions recorded in a glossary or ADRs |
| [`code-review`](https://www.skills.sh/mattpocock/skills/code-review) | Review a diff from a specified Git ref against both repository standards and the originating spec. | Findings with file locations and the affected standard or requirement |
| [`wizard`](https://www.skills.sh/mattpocock/skills/wizard) | Build an interactive script for setup or a migration that requires human actions and confirmations. | A staged script with progress, explicit confirmation points, and a completion summary that omits secret values |
| [`wait-what`](https://www.skills.sh/mattpocock/skills/wait-what) | Restate an explanation when the user loses the thread. Supply the immediate context and use the project's glossary terms. | Short explanation of where the work stands and what follows |

### Matt Pocock’s AI Engineer Workshop 2026

[Workshop skill collection](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project)

| Skill | Use when | Expected output |
| --- | --- | --- |
| [`write-a-prd`](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project/write-a-prd) | Turn a problem, user needs, and design decisions into a product requirements document. | PRD with scope, user stories, and implementation or testing decisions |
| [`prd-to-issues`](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project/prd-to-issues) | Split an existing PRD into independently actionable vertical slices. | Local issue drafts with acceptance criteria and dependencies |
| [`improve-codebase-architecture`](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project/improve-codebase-architecture) | Investigate coupling, shallow interfaces, and hard-to-test module boundaries. | Refactor proposals tied to concrete friction and boundary tests |
| [`grill-me`](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project/grill-me) | Stress-test a plan one question at a time, resolving dependent decisions in order. Use this workshop variant or the personal wrapper below. | Agreed decisions and unresolved questions |
| [`tdd`](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project/tdd) | Develop behavior in short test-and-implementation cycles through public interfaces. | Behavioral tests and results showing the targeted behavior now passes |
| [`better-sqlite3-rebuild`](https://www.skills.sh/mattpocock/ai-engineer-workshop-2026-project/better-sqlite3-rebuild) | Troubleshoot a native module load error caused by a Node.js ABI mismatch in a project using `better-sqlite3`. | Confirmed runtime mismatch, rebuild result, and successful retry of the failing command |

### Personal skills repository

Use [Sambhav242005/skills](https://github.com/Sambhav242005/skills) for the personal skills below. The references above link to their upstream repositories.

| Skill | Use when |
| --- | --- |
| [`premium-app-ux`](https://github.com/Sambhav242005/skills/blob/master/premium-app-ux/SKILL.md) | Review or improve an existing app's end-to-end experience, including interaction states and error recovery. |
| [`routing-harness`](https://github.com/Sambhav242005/skills/blob/master/routing-harness/SKILL.md) | Coordinate agent work with verification and usage reporting when the user explicitly invokes or requests it. |
| [`skillshare`](https://github.com/Sambhav242005/skills/blob/master/skillshare/SKILL.md) | Manage or sync skills and related configuration across tools when requested. |
| [`find-skills`](https://github.com/Sambhav242005/skills/blob/master/find-skills/SKILL.md) | Discover an installable skill for a requested capability and check its source and fit before installation. |
| [`grill-me`](https://github.com/Sambhav242005/skills/blob/master/grill-me/SKILL.md) | Explicitly invoke a structured interview to stress-test a plan. Calls `grilling`. |
| [`grill-with-docs`](https://github.com/Sambhav242005/skills/blob/master/grill-with-docs/SKILL.md) | Stress-test a design while recording decisions and glossary terms. Calls `grilling` and `domain-modeling`. |
| [`grilling`](https://github.com/Sambhav242005/skills/blob/master/grilling/SKILL.md) | Work through dependent design decisions in rounds until the plan is clear. |
| [`handoff`](https://github.com/Sambhav242005/skills/blob/master/handoff/SKILL.md) | On explicit request, prepare a continuation note with current state, evidence, open issues, and suggested skills. |
| [`harness-engineering`](https://github.com/Sambhav242005/skills/blob/master/harness-engineering/SKILL.md) | Design agent execution boundaries, evaluation loops, durable logs, rollback, and approval points. |
| [`impeccable`](https://github.com/Sambhav242005/skills/blob/master/impeccable/SKILL.md) | Design or refine a frontend interface, including visual hierarchy, accessibility, and responsive behavior. |
| [`implement-spec`](https://github.com/Sambhav242005/skills/blob/master/implement-spec/SKILL.md) | On explicit request, implement an existing spec and its tickets on an integration branch. |
| [`literature_search_arxiv`](https://github.com/Sambhav242005/skills/blob/master/literature_search_arxiv/SKILL.md) | Use `literature-search-arxiv` to find and retrieve arXiv papers for research and prior-art review. |
| [`loop-me`](https://github.com/Sambhav242005/skills/blob/master/loop-me/SKILL.md) | On explicit request, interview the user to define a recurring workflow and produce its workflow spec. |
| [`mcp-builder`](https://github.com/Sambhav242005/skills/blob/master/mcp-builder/SKILL.md) | Design and implement MCP servers with well-scoped tools and clear interfaces. |
| [`memory-systems`](https://github.com/Sambhav242005/skills/blob/master/memory-systems/SKILL.md) | Design persistent agent memory and evaluate retention, retrieval, and consolidation. |
| [`migrate-to-shoehorn`](https://github.com/Sambhav242005/skills/blob/master/migrate-to-shoehorn/SKILL.md) | Migrate TypeScript test fixtures from type assertions to typed partial fixtures using Shoehorn. |
| [`multi-agent-patterns`](https://github.com/Sambhav242005/skills/blob/master/multi-agent-patterns/SKILL.md) | Evaluate whether multiple agents are justified and design coordination, context isolation, and handoffs. |

## Using or adding skills

1. Start with the primary workflow for the requested outcome. Add another only when the change crosses its boundary.
2. Use an installed skill if its actual trigger, permissions, and output fit. Otherwise follow the linked PPES procedure directly.
3. When packaging a project skill, record its invocation, inputs, prerequisites, verification command, expected output, and failure handling. Keep the detailed procedure with the skill and link it here.
4. Update the map when a workflow or file moves. Keep repository-wide rules in [AGENTS.md](../AGENTS.md) and enforcement in the repository's tools.
