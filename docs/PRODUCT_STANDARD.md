# Product standard

Make intent easy to specify and execution easy to verify. The product owner defines the outcome, acceptable trade-offs, and what evidence is enough to ship. Agents can surface options, draft criteria, and execute agreed work. When an unresolved choice materially changes the user experience or scope, record it and bring it to the decision owner.

## Product discovery and delivery

| Concept | Instruction to use in a project brief |
| --- | --- |
| Aha moment | Identify the first experience that demonstrates value. Shorten the path to it and observe a first-time user attempting it. |
| Activation | Define an observable first-value event, its population, and time window. For example, track new users who complete a first project within one day. |
| Friction | Remove or defer steps that are unnecessary before first value. Preserve steps that protect the user or establish required information. |
| Jobs to Be Done | Name the outcome the user seeks and the situation that triggers it. Evaluate features against that job. |
| User story | Identify who needs the capability, what they want to do, and why it matters. |
| Acceptance criteria | Specify observable success, relevant edge cases, and failure or recovery behaviour. Link criteria to checks and evidence. |
| MVP | Identify a risky product assumption and build the smallest usable experience that can test it. Define what result would change the next decision. |
| Core loop | Describe the recurring trigger, action, value delivered, and reason to return. Verify the loop with representative users. |
| North Star metric | Select a primary measure tied to delivered value. Define its event, denominator where applicable, and time window. |
| Retention | Define a cohort and a meaningful return action. Compare how many repeat that action after a specified interval. |
| Feature creep | Keep additions tied to the core job or a documented hypothesis. Record out-of-scope requests so they can be considered separately. |
| Fake door test | Test interest before implementation with an entry point that clearly explains availability when opened. Treat clicks as an interest signal and validate demand with stronger evidence where needed. |

## Feature brief

- User and job
- Intended outcome and first value event
- Scope, non-goals, and material decisions with owners
- Acceptance criteria and failure or recovery behaviour
- Evidence required to ship and how it will be collected
- Product hypothesis, measurement window, and decision rule where applicable

A tracer bullet tests whether the system connects end to end. An MVP tests a product assumption. In GraphSync, one agent completing a task through the real system is a tracer bullet. Observing whether developers repeatedly use its handoff to resume work tests a product assumption. An acceptance check can give a fresh agent only the handoff, verify successful continuation, and record how much context it needed.

See [engineering patterns](ENGINEERING_PATTERNS.md), [UI design](UI.md), [testing](TESTING.md), and the [skill map](SKILL_MAP.md).

Source for the product vocabulary [Vineer’s product cards](https://x.com/vineerpasam/status/2128919424581431538).
