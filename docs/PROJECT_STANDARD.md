# Project standard

The product owner sets the intended outcome, material trade-offs, and evidence required to ship. Use the [product brief](PRODUCT_STANDARD.md#feature-brief) to capture those decisions before delegating implementation. Use [production engineering patterns](ENGINEERING_PATTERNS.md) to turn failure cases into checks.

## **1. Your engineering philosophy**

These should be the fundamental principles behind your projects.

| Principle                          | Meaning                                                                                   |
| ---------------------------------- | ----------------------------------------------------------------------------------------- |
| Engineering first                  | Solve the actual technical problem before focusing on presentation.                       |
| Architecture before implementation | Understand components, dependencies and constraints before writing production code.       |
| Evidence over assumptions          | Validate ideas through experiments, benchmarks and working prototypes.                    |
| Prevention over correction         | Make incorrect behavior impossible where practical, rather than repeatedly correcting it. |
| Deterministic by default           | Use conventional algorithms and rules wherever AI is unnecessary.                         |
| AI with purpose                    | Use AI where it provides a measurable advantage.                                          |
| Human and agent readability        | Both humans and coding agents should understand the project.                              |
| Resource efficiency                | Optimize memory, compute, latency, tokens and operational cost.                           |
| Working software over claims       | Never consider a feature complete without verifying its functionality.                    |
| Local-first when practical         | Prefer local execution, privacy and ownership when requirements permit.                   |
| Simplicity over complexity         | Every additional component must justify its existence.                                    |
| Continuous improvement             | Convert discovered mistakes into reusable engineering safeguards.                         |

## **3. Standard project lifecycle**

Rather than going directly from an idea to a complete application, projects should progress through controlled stages.

One of your most important principles should be **validate the hardest assumption first**.

For your Android offline voice agent, for example, there is no point integrating ASR, LLM and TTS models before proving that Android permits the required SIM-call audio capture and injection.

Similarly, for a new neural architecture, prove that one modified layer works before replacing every layer in a 27B model.

## 13. How every new project should start

Before we ask a coding agent to implement the project, we should complete a project initialization review.

## **Project initialization checklist**

**Problem and research**
- [ ] Problem statement and objectives
- [ ] Existing solutions and alternatives
- [ ] Hardest technical assumption
- [ ] Hardware and resource constraints

**Architecture and design**
- [ ] Component boundaries
- [ ] Data model and interfaces
- [ ] Security and permission model
- [ ] Feature map and acceptance criteria

**Engineering setup**
- [ ] Repository structure
- [ ] Coding standards and enforceable lint rules
- [ ] Git branches and commit convention
- [ ] GitHub PR and issue templates
- [ ] Development and verification commands

**Testing and delivery**
- [ ] Testing strategy
- [ ] Required test cases for initial features
- [ ] CI workflow and merge protection
- [ ] Deployment and rollback strategy
- [ ] Definition of done


## 14. Additional engineering standards we should adopt

We should include the following concepts as part of your overall engineering methodology.

| Standard or methodology           | Application                                            |
| --------------------------------- | ------------------------------------------------------ |
| Specification-driven development  | Define requirements before implementing                |
| Test-driven development           | Write behavioral tests before critical implementations |
| Design by contract                | Explicit preconditions, postconditions and invariants  |
| Architecture fitness functions    | Automatically enforce architectural properties         |
| Conventional Commits              | Consistent Git history                                 |
| Semantic Versioning               | Predictable release compatibility                      |
| Trunk-based development           | Small, frequent integrations                           |
| OWASP ASVS                        | Web application security requirements                  |
| Twelve-Factor App                 | Deployable application design                          |
| Software Bill of Materials        | Dependency and supply-chain visibility                 |
| OpenAPI                           | Machine-readable REST API contracts                    |
| JSON Schema                       | Structured data validation                             |
| OpenTelemetry                     | Standardized observability                             |
| Architecture Decision Records     | Preserve significant technical decisions               |
| Harness engineering               | Reliable environments for coding agents                |
| ASD-STE100-inspired documentation | Clear and unambiguous technical writing                |

These are candidate standards, not mandatory dependencies for every project.

## 15. The final reusable standard repository

Instead of manually creating all these files every time, we should eventually create a dedicated GitHub template repository containing your personal standards.

```
project-engineering-standard/
├── README.md
├── AGENTS.md
│
├── docs/
│   ├── PROJECT_STANDARD.md
│   ├── COLLABORATION_STANDARD.md
│   ├── CODING_STANDARD.md
│   ├── ARCHITECTURE_STANDARD.md
│   ├── DOCUMENTATION_STANDARD.md
│   ├── GIT_STANDARD.md
│   ├── TESTING_STANDARD.md
│   ├── CI_CD_STANDARD.md
│   ├── SECURITY_STANDARD.md
│   ├── AI_EVALUATION_STANDARD.md
│   ├── AGENT_EXECUTION_STANDARD.md
│   ├── PERFORMANCE_STANDARD.md
│   └── RELEASE_STANDARD.md
│
├── templates/
│   ├── python/
│   ├── typescript/
│   ├── fullstack/
│   ├── ai-ml/
│   ├── research/
│   └── embedded/
│
├── policies/
├── scripts/
├── tests/
└── .github/
```

Eventually, we could create a project generator that takes the project type, requirements and technology stack, then generates the appropriate structure, documentation, lint rules, testing framework, GitHub templates and CI/CD configuration.

The generator should not just create Markdown instructions. It should create the actual enforceable engineering environment.

## Core rules

- Understand the problem and validate the hardest assumption before implementation.
- Define acceptance criteria and verify critical behavior with evidence.
- Use self-documenting code and enforce architectural rules with tools where practical.
- Investigate recurring mistakes and implement safeguards.
- Require applicable verification before merging and recovery steps before deployment.
- Make research reproducible and establish reliable agent execution before scaling.
- Justify added complexity and support completion claims with evidence.
