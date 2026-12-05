# Project layout

Only `README.md` and `AGENTS.md` should remain as project documentation in the root directory. All other project documentation should live inside `docs/`.

```
project/
│
├── README.md
├── AGENTS.md
│
├── docs/
│   ├── project/
│   │   ├── CONTEXT.md
│   │   ├── SPEC.md
│   │   ├── FEATURE_MAP.md
│   │   ├── PLAN.md
│   │   └── TODO.md
│   │
│   ├── architecture/
│   │   ├── ARCHITECTURE.md
│   │   ├── DESIGN.md
│   │   ├── PROJECT_STRUCTURE.md
│   │   ├── API.md
│   │   ├── DATA_MODEL.md
│   │   └── DECISIONS.md
│   │
│   ├── engineering/
│   │   ├── CODING_STANDARD.md
│   │   ├── CONVENTIONS.md
│   │   ├── GIT_STANDARD.md
│   │   ├── TESTING.md
│   │   ├── CI_CD.md
│   │   ├── SECURITY.md
│   │   └── MISTAKES.md
│   │
│   ├── research/
│   │   ├── RESEARCH.md
│   │   ├── EXPERIMENTS.md
│   │   └── BENCHMARKS.md
│   │
│   └── operations/
│       ├── DEPLOYMENT.md
│       ├── MONITORING.md
│       ├── RUNBOOK.md
│       └── RELEASE.md
│
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── security.yml
│   │   ├── release.yml
│   │   └── deploy.yml
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug.yml
│   │   ├── feature.yml
│   │   └── research.yml
│   ├── pull_request_template.md
│   ├── CODEOWNERS
│   └── dependabot.yml
│
├── src/
├── tests/
├── evals/
├── benchmarks/
├── scripts/
├── contracts/
├── artifacts/
│
├── .gitignore
├── .gitattributes
├── .editorconfig
├── .env.example
└── .github/commit-template.txt
```

This is the full reference structure. Smaller projects should only create the files and directories they actually need.

GitHub integration files remain in their required locations because they are operational configuration rather than general project documentation.

## **Documentation responsibilities**

| File                 | Responsibility                                            |
| -------------------- | --------------------------------------------------------- |
| `README.md`          | Explain the project to a new user or developer.           |
| `AGENTS.md`          | Entry point for coding agents and mandatory instructions. |
| `CONTEXT.md`         | Current project knowledge and state.                      |
| `SPEC.md`            | What the system must do.                                  |
| `FEATURE_MAP.md`     | User-facing features and their acceptance criteria.       |
| `ARCHITECTURE.md`    | Components, responsibilities and boundaries.              |
| `DESIGN.md`          | How components work internally.                           |
| `DECISIONS.md`       | Why significant decisions were made.                      |
| `CODING_STANDARD.md` | How production code must be written.                      |
| `TESTING.md`         | What to test, how to test and when to test.               |
| `CI_CD.md`           | Automated verification and deployment policies.           |
| `GIT_STANDARD.md`    | Branches, commits, pull requests and releases.            |
| `MISTAKES.md`        | Root causes, corrections and permanent safeguards.        |

Each piece of information should have one authoritative location. Other documents should reference it instead of duplicating it.

## Documentation by project scope

### **Essential files — every substantial project**

**README.md**

Project overview, installation and usage

**AGENTS.md**

Mandatory instructions for coding agents

**CONTEXT.md**

Current project knowledge and context

**SPEC.md**

Requirements and acceptance criteria

**ARCHITECTURE.md**

System components and boundaries

**DESIGN.md**

Detailed technical design

**PLAN.md**

Implementation phases and milestones

**TODO.md**

Actionable tasks and progress

**TESTING.md**

Testing and verification requirements

**DECISIONS.md**

Architectural decisions and reasoning

**CONVENTIONS.md**

Engineering and coding conventions

### **Extended files — when justified**

| File                   | Purpose                                       |
| ---------------------- | --------------------------------------------- |
| `RESEARCH.md`          | Papers, alternative approaches and hypotheses |
| `EXPERIMENTS.md`       | Experimental methods and results              |
| `BENCHMARKS.md`        | Reproducible performance measurements         |
| `API.md`               | Interface and API contracts                   |
| `DATA_MODEL.md`        | Database schemas and data relationships       |
| `FEATURE_MAP.md`       | User-visible features and workflows           |
| `PROJECT_STRUCTURE.md` | Repository navigation and boundaries          |
| `MISTAKES.md`          | Previous failures and corrective actions      |
| `SECURITY.md`          | Threat model and security requirements        |
| `RISKS.md`             | Known limitations, risks and blockers         |
| `HARDWARE.md`          | Hardware requirements and configurations      |
| `HANDOFF.md`           | Evidence-backed agent handoffs                |
| `.env.example`         | Environment configuration template            |

The documentation itself must remain concise and modular. Agents should retrieve only relevant sections rather than loading every Markdown file into their context window.

## **8. Agent-friendly repository structure**

The directory structure should communicate the architecture even before an agent reads the code.

An example for your preferred Python backend and Next.js frontend:

```
project/
├── README.md
├── AGENTS.md
├── CONTEXT.md
├── SPEC.md
├── ARCHITECTURE.md
├── DESIGN.md
├── PLAN.md
├── TODO.md
├── DECISIONS.md
│
├── docs/
│   ├── engineering/
│   ├── research/
│   ├── features/
│   └── experiments/
│
├── backend/
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   ├── adapters/
│   ├── intelligence/
│   └── api/
│
├── frontend/
│   ├── app/
│   ├── features/
│   ├── components/
│   └── lib/
│
├── contracts/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── architecture/
│   ├── security/
│   └── e2e/
│
├── evals/
├── benchmarks/
├── scripts/
├── artifacts/
└── .github/workflows/
```

Folder names must correspond to actual responsibilities, and dependency rules should enforce those responsibilities.

This is an illustrative structure, not something to impose on every small script, research experiment or embedded project.
