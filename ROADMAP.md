# Orchestrix Master Roadmap

Approved roadmap | 27 November 2026 | Version 1.0

## How to use this roadmap

- Find your current phase and step in PROGRESS.md, then open only the corresponding phase below.
- IDs are stable: P03 means phase 3; P03-S02 means its second implementation step.
- Each estimate includes learning, implementation, debugging, tests, interview preparation, and documentation. It is a planning estimate, not a deadline.
- Tick steps only after their relevant checks have actually passed. A generated file or suggested test is not proof of completion.
- Start a phase only after explicit approval. At every new phase, read this roadmap, the latest progress, and the previous phase handoff; verify the relevant repository and test state.

## Project objectives and constraints

Orchestrix is a multi-agent AI software engineering platform for authorized JavaScript and TypeScript repositories, initially focused on Node.js and Express. It accepts a development task, selects repository context, proposes controlled changes, runs tests in an isolated environment, displays evidence, and creates a GitHub pull request after explicit human approval.

The project is also a practical portfolio for AI Engineer and Software Development Engineer internships. The user knows React, basic backend development, and Python fundamentals; AI may generate code, but the user should understand significant components and decisions. Available time is 3-3.5 hours per day, six days a week. Minimize spending, prioritize local and free tools, and obtain explicit approval before any expense.

## Schedule and cost at a glance

- Base estimate: 415 hours across 16 phases. Contingency: 83 hours. Total planning estimate: 498 hours.
- At 18-21 hours per week, 498 hours is approximately 24-28 weeks. Four to five months is an aspiration, not a guarantee; scope reduction or faster progress would be necessary.
- Local development baseline: INR 0 planned spending if existing hardware and suitable free model access are sufficient. Mocks and fixtures can avoid model costs during many tests.
- Local electricity, internet, and existing hardware are not priced in this estimate. Real inference and public deployment may cost money. Check current prices, free-tier conditions, limitations, and secure execution options before selecting providers. The cost of a suitable public setup is unknown until then; configure caps and alerts when available. No expenditure without explicit approval.

## Scope and target architecture

The first complete MVP handles an authorized repository, one task, controlled changes, isolated tests, readable results, human approval, and PR creation, with authentication, authorization, persistent state, and failure reporting. Expand multi-agent coordination and production hardening after this end-to-end slice.

User > Next.js web app > Express API > PostgreSQL and Redis Streams > Python workers and LangGraph > controlled sandbox. Express also integrates with GitHub through a GitHub App. The frontend shows progress, diffs, tests, review findings, and approvals.

- Web: Next.js, React, Tailwind CSS.
- Application API: Node.js and Express own authentication, authorization, application data, and approvals.
- AI engine: Python, FastAPI, LangGraph; Planner, Developer, Tester, and Reviewer communicate through validated structures and shared workflow state.
- Storage and jobs: PostgreSQL is the durable source of truth; Redis Streams coordinates asynchronous jobs and transient events. Workers report results durably.
- Execution: disposable controlled sandboxes with non-root execution, restricted tools and networking, resource limits, timeouts, secret protection, and cleanup.
- Integration: GitHub App, least-privilege repository authorization, signature-verified webhooks, isolated branches, and PR creation only after approval.
- Monorepo: apps/web, apps/api, apps/ai-engine, packages/contracts, infrastructure, docs, tests.

Repository content and model output are untrusted. Docker alone is not sufficient proof of isolation from hostile arbitrary code. If strong public execution cannot be verified and afforded, use a controlled demonstration and document the limits. Never automatically merge changes.

## Mandatory execution cycle

1. Brief phase introduction: objective, scope, dependencies, deliverables, estimated effort, and completion criteria.
2. Prerequisite topic names ONLY, grouped as must know, learn while implementing, and optional. Avoid repeating confirmed topics.
3. Independent learning using external resources. STOP until the user explicitly confirms completion.
4. Concise revision and practical MCQs. Let the user answer before revealing solutions; briefly address important gaps.
5. Implement one logical step at a time. Identify files and commands, explain significant decisions concisely, and wait for user validation before dependent work.
6. Test relevant behavior, edge cases, contracts, security, and reliability. Record actual outcomes and fix blockers.
7. Ask project-specific AI Engineer and SDE interview questions. Let the user attempt answers before feedback.
8. Update progress, decisions, known issues, and interview notes; recommend an appropriate Git commit.
9. Create a concise context handoff. Wait for explicit approval before the next phase.

If a significant new topic arises during implementation, provide topic names and wait for independent learning and confirmation. Avoid lengthy tutorials unless explicitly requested.

## Master phase overview

The primary path runs P01 through P16 in sequence. P07 API and data design can begin earlier, but integration with execution depends on P06. Wireframes, documentation drafts, benchmark design, and interview notes can be prepared alongside related work; this does not assume simultaneous work by a solo developer.

| Phase | Objective | Depends on | Hours | Cumulative | Priority |
|---|---|---|---:|---:|---|
| P01 | Product scope and architecture | None | 20 | 20 | MVP |
| P02 | Monorepo and local environment | P01 | 20 | 40 | MVP |
| P03 | Model integration and early evaluation | P02 | 25 | 65 | MVP |
| P04 | Repository intelligence | P03 | 25 | 90 | MVP |
| P05 | Single Developer agent | P04 | 25 | 115 | MVP |
| P06 | Controlled sandbox and test execution | P05 | 25 | 140 | MVP |
| P07 | Application API and persistence | P02, P06 | 30 | 170 | MVP |
| P08 | Background jobs and recovery | P07 | 30 | 200 | MVP |
| P09 | GitHub App and human-approved PR | P07, P08 | 25 | 225 | MVP |
| P10 | Core frontend and first end-to-end slice | P09 | 25 | 250 | MVP |
| P11 | LangGraph orchestration | P10 | 30 | 280 | Core |
| P12 | Specialized agents | P11 | 25 | 305 | Core |
| P13 | Evaluation and workflow improvement | P12 | 30 | 335 | Core |
| P14 | Security, reliability, and observability | P13 | 30 | 365 | Core |
| P15 | Deployment and release validation | P14 | 25 | 390 | Core |
| P16 | Documentation, portfolio, and interviews | P15 | 25 | 415 | Core |

## Phase plans

### P01 - Product scope and architecture
**Effort:** 20 hours | **Dependencies:** None | **Priority:** MVP
**Objective and deliverable:** Product scope and architecture.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** MVP scoping; user stories; HTTP APIs; relational data modeling; threat modeling.
- **Learn while implementing:** Architecture decision records; API contracts; acceptance criteria.
- **Optional:** Sequence diagrams.
#### Implementation checklist
- [x] **P01-S01:** Define users, supported repositories, task lifecycle, acceptance criteria, and MVP exclusions.
- [x] **P01-S02:** Draw service boundaries, data flow, initial schema, and API contracts.
- [x] **P01-S03:** Create early frontend wireframes and a threat model covering repository code, model output, and GitHub access. (`WIREFRAMES.md` and `THREAT_MODEL.md` reviewed and approved by the user on 6 December 2026; these remain design artifacts, not evidence of implemented or tested controls.)
- [x] **P01-S04:** Record risks, milestones, initial benchmark cases, and architecture decisions. (`RISK_REGISTER.md`, `MILESTONE_CRITERIA.md`, and `BENCHMARK_PLAN.md` are approved; the user confirmed the consolidated ADR set D-001â€“D-010 in `DECISIONS.md` on 6 December 2026.)
**P01-S02 approved architecture baseline (6 December 2026):**

- **Service boundaries:** Next.js web app; Express application API; Python/FastAPI AI engine; LangGraph workflow orchestration; PostgreSQL durable storage; Redis Streams background-job coordination; controlled sandbox; GitHub App integration.
- **Deployment approach:** Begin with a modular architecture and separately runnable processes where needed; do not split everything into independently operated microservices prematurely.
- **Data flow:** The web app submits requests to Express. Express authenticates and authorizes, persists tasks, and dispatches background work. Python workers execute the AI workflow; controlled execution runs tests. Results are persisted and exposed through Express to the web app. Start with status polling rather than SSE/WebSockets.
- **Initial schema:** `users`, `organizations`, `memberships`, `projects`, `repositories`, `tasks`, `executions`, `reviews`, and `approvals`. A task can have multiple execution attempts; reviews and approval decisions are associated with an execution. Exact constraints and migrations are deferred to implementation.
- **API contract groups:** Authentication; organizations/projects; repositories; tasks; executions/reviews; approvals/GitHub webhooks. Task submission is asynchronous (`202 Accepted`) and returns a task ID. All authorization is enforced by Express, not merely hidden in the UI.
- **Agent workflow target:** LangGraph coordinates Planner, Developer, Tester, and Reviewer through typed/validated shared workflow state and bounded feedback loops. PostgreSQL remains the durable source of truth; Redis Streams coordinates background jobs; checkpoints support recovery. Agents do not receive unrestricted database access or uncontrolled direct messaging.
- **Implementation sequence:** Build the single-Developer end-to-end MVP first (P05), then add LangGraph orchestration (P11) and specialized agents (P12). The four-agent architecture is the target design, not a claim that all agents exist in the first MVP.
- **Human boundary:** A person must explicitly approve before GitHub PR creation. Automatic merging remains excluded.

**Validation and completion:** User-approved scope and architecture; major data flows, service boundaries, initial schema, API groups, and trust boundaries are documented. Detailed endpoint schemas, exact database constraints, and implementation-level security controls remain to be finalized in their relevant phases.
**P01-S03 completion (6 December 2026):** The user reviewed and approved `WIREFRAMES.md` and `THREAT_MODEL.md`. The wireframes define the navigation, core screens, task journey, and approval experience. The threat model records assets, trust boundaries, 15 initial threats, qualitative ratings, mitigations, ownership, and validation mapping. These are planning artifacts only; no security controls or tests are claimed as implemented.

**P01-S04 working scope:**
- Build a risk register that distinguishes product/schedule, technical, AI-quality, security, integration, and cost risks; record likelihood, impact, mitigation, owner/phase, and residual risk.
- Confirm milestone exit criteria for P01, P05, P06, P10, P12, P13, P15, and P16 without assigning fixed calendar dates.
- Define initial benchmark cases for feature implementation, bug fixing, refactoring, security/maintainability improvement, and failure/adversarial handling. `BENCHMARK_PLAN.md` specifies B01â€“B05, prompts, acceptance criteria, expected checks, fixture plan, comparison protocol, metrics, and run-record fields. Immutable fixture commits and benchmark measurements remain pending P13.
- Review architecture decisions and maintain stable ADR identifiers, status, rationale, alternatives, deferred choices, and consequences in `DECISIONS.md`. Existing D-001â€“D-010 are the initial ADR set; the user approved the consolidated set on 6 December 2026.
- Keep benchmark results as pending until runs are actually performed; do not invent baseline metrics.

**P01-S04 risk register (6 December 2026):** The user approved the initial 15-entry project risk register in `RISK_REGISTER.md`. It covers scope/schedule, AI quality and prompt injection, sandbox isolation, repository intelligence, model availability/cost, background-job reliability, GitHub integration, data/application security, multi-agent complexity, infrastructure, evaluation quality, dependency execution, and architecture rework. Ratings are qualitative planning estimates; all entries remain open until mitigations have implementation and validation evidence. Detailed security scenarios remain in `THREAT_MODEL.md`.

**P01-S04 status (6 December 2026):** Risk register and milestone exit criteria are approved. The user approved the five benchmark categories and comparison methodology; `BENCHMARK_PLAN.md` now specifies B01â€“B05. Fixture repositories, immutable commit SHAs, evaluation harness, and measurements remain pending P13. Existing ADRs D-001â€“D-010 have been reviewed, documented with rationale/alternatives/consequences, and explicitly approved by the user on 6 December 2026. P01-S04 is complete. No benchmark performance claim is made until measured.

**P01 completion and handoff (6 December 2026):** P01-S01 through P01-S04 are complete as planning and architecture work. The user approved the consolidated ADR set D-001â€“D-010. The P01 handoff is recorded in `PHASE_HANDOFF.md`. No application implementation, benchmark execution, or security-control validation is claimed. P02 remains unstarted and requires explicit user approval.

**Main risk:** Scope exceeds available time.

### P02 - Monorepo and local environment
**Effort:** 20 hours | **Dependencies:** P01 | **Priority:** MVP
**Objective and deliverable:** Monorepo and local environment.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Git; monorepos; Node.js package management; Python virtual environments; Docker basics.
- **Learn while implementing:** Docker Compose; environment variables; linting; formatting.
- **Optional:** Workspace package managers.
#### Implementation checklist
- [x] **P02-S01:** Create the repository structure and development instructions.
- [x] **P02-S02:** Configure local application services, PostgreSQL, Redis, and environment examples.
- [x] **P02-S03:** Add formatting, linting, basic automated checks, and CI foundations.
**Validation and completion:** Services start locally; documented checks pass on a clean setup; secrets are excluded from version control.
**Main risk:** Machine resource limits or inconsistent local setup.

### P03 - Model integration and early evaluation
**Effort:** 25 hours | **Dependencies:** P02 | **Priority:** MVP
**Objective and deliverable:** Model integration and early evaluation.
**Minimum expected expense:** INR 0 locally using mocks; real model access may require approved spending.
#### Prerequisite topic names only
- **Must know:** LLM APIs; prompts; structured outputs; JSON validation; token usage.
- **Learn while implementing:** Tool calling; retries; timeouts; provider adapters.
- **Optional:** Local model inference.
#### Implementation checklist
- [ ] **P03-S01:** Build a provider-independent model interface with a mock provider.
- [ ] **P03-S02:** Validate structured responses; handle failures, timeouts, and bounded retries.
- [ ] **P03-S03:** Track tokens and estimated costs; add per-task limits.
- [ ] **P03-S04:** Create a small, reproducible evaluation fixture and record baseline results.
**Validation and completion:** Mock-based tests pass; malformed outputs are rejected; usage and limits are observable. A real-provider check requires a suitable free option or approved spending.
**Main risk:** Free model availability, rate limits, or insufficient local hardware.

### P04 - Repository intelligence
**Effort:** 25 hours | **Dependencies:** P03 | **Priority:** MVP
**Objective and deliverable:** Repository intelligence.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Filesystem traversal; Git basics; path validation; dependency manifests.
- **Learn while implementing:** File filtering; context selection; secret redaction.
- **Optional:** Code indexing.
#### Implementation checklist
- [ ] **P04-S01:** Scan a controlled repository and identify supported project metadata.
- [ ] **P04-S02:** Exclude sensitive, generated, binary, and irrelevant files.
- [ ] **P04-S03:** Select bounded relevant context for a task; validate paths and size limits.
- [ ] **P04-S04:** Add representative repository fixtures and traversal/security tests.
**Validation and completion:** Fixtures produce relevant context; excluded paths and traversal attempts are rejected; output size is bounded.
**Main risk:** Missing relevant context or including sensitive content.

### P05 - Single Developer agent
**Effort:** 25 hours | **Dependencies:** P04 | **Priority:** MVP
**Objective and deliverable:** Single Developer agent.
**Minimum expected expense:** INR 0 locally using mocks; real model access may require approved spending.
#### Prerequisite topic names only
- **Must know:** Structured model outputs; unified diffs; patch validation; Git working trees.
- **Learn while implementing:** Task context construction; change constraints.
- **Optional:** Syntax-aware diffing.
#### Implementation checklist
- [ ] **P05-S01:** Define a bounded task and structured change proposal.
- [ ] **P05-S02:** Generate and validate changes against an isolated fixture.
- [ ] **P05-S03:** Reject invalid paths, unauthorized files, malformed patches, and excessive changes.
- [ ] **P05-S04:** Record baseline task success, runtime, and model usage.
**Validation and completion:** A fixture task yields a reviewable valid diff; invalid or out-of-scope changes are rejected.
**Main risk:** Incorrect patches or model output that appears valid but fails tests.

### P06 - Controlled sandbox and test execution
**Effort:** 25 hours | **Dependencies:** P05 | **Priority:** MVP
**Objective and deliverable:** Controlled sandbox and test execution.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Container isolation; Linux permissions; process exit codes; resource limits.
- **Learn while implementing:** Non-root execution; network restrictions; timeout enforcement; cleanup.
- **Optional:** Stronger sandbox isolation technologies.
#### Implementation checklist
- [ ] **P06-S01:** Define allowed commands, execution limits, and the sandbox threat model.
- [ ] **P06-S02:** Run approved tests in disposable workspaces with non-root execution, restricted networking, timeouts, and resource limits.
- [ ] **P06-S03:** Capture bounded test output and clean up workspaces and processes.
- [ ] **P06-S04:** Test path escapes, denied commands, resource exhaustion, and secret exposure.
**Validation and completion:** Normal fixture tests run; prohibited actions are blocked in the tested environment; cleanup and failure paths are verified.
**Main risk:** Container escape or unsafe host exposure; Docker alone does not prove hostile-code safety.

### P07 - Application API and persistence
**Effort:** 30 hours | **Dependencies:** P02, P06 | **Priority:** MVP
**Objective and deliverable:** Application API and persistence.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Express routing; authentication; authorization; PostgreSQL; SQL migrations.
- **Learn while implementing:** Ownership checks; transaction boundaries; session security.
- **Optional:** Row-level security.
#### Implementation checklist
- [ ] **P07-S01:** Implement users, projects, repositories, tasks, executions, reviews, and approvals.
- [ ] **P07-S02:** Add authentication, authorization, validation, and database migrations.
- [ ] **P07-S03:** Define task-state transitions and contract tests.
- [ ] **P07-S04:** Add audit records for sensitive actions.
**Validation and completion:** API and database integration tests pass, including cross-user access denial and invalid state transitions.
**Main risk:** Authorization gaps or inconsistent task state.

### P08 - Background jobs and recovery
**Effort:** 30 hours | **Dependencies:** P07 | **Priority:** MVP
**Objective and deliverable:** Background jobs and recovery.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Redis Streams; asynchronous workers; message acknowledgment; idempotency.
- **Learn while implementing:** Retries; cancellation; recovery; progress events.
- **Optional:** Dead-letter queues.
#### Implementation checklist
- [ ] **P08-S01:** Publish persisted tasks to the job stream and consume them with Python workers.
- [ ] **P08-S02:** Store progress and terminal outcomes durably; expose progress events.
- [ ] **P08-S03:** Implement bounded retries, idempotency, cancellation, and abandoned-job recovery.
- [ ] **P08-S04:** Test duplicate delivery, worker termination, and partial failures.
**Validation and completion:** Duplicate messages do not create duplicate effects; a killed worker is recovered or fails visibly; cancellation is verified.
**Main risk:** Lost jobs, duplicate effects, or conflicting state.

### P09 - GitHub App and human-approved PR
**Effort:** 25 hours | **Dependencies:** P07, P08 | **Priority:** MVP
**Objective and deliverable:** GitHub App and human-approved PR.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** GitHub Apps; installation permissions; Git branches; commits; pull requests.
- **Learn while implementing:** Webhook signatures; installation tokens; least-privilege permissions.
- **Optional:** Webhook replay protection.
#### Implementation checklist
- [ ] **P09-S01:** Connect an authorized test repository through a GitHub App.
- [ ] **P09-S02:** Verify webhooks and protect installation credentials.
- [ ] **P09-S03:** Create an isolated branch and commit only an approved diff.
- [ ] **P09-S04:** Require explicit approval before PR creation; prevent duplicate PR actions.
**Validation and completion:** An approved fixture task creates a PR in a test repository; unapproved, unauthorized, and replayed requests are rejected.
**Main risk:** Excessive GitHub permissions or unintended repository changes.

### P10 - Core frontend and first end-to-end slice
**Effort:** 25 hours | **Dependencies:** P09 | **Priority:** MVP
**Objective and deliverable:** Core frontend and first end-to-end slice.
**Minimum expected expense:** INR 0 locally using mocks; real model access may require approved spending.
#### Prerequisite topic names only
- **Must know:** Next.js routing; React state; forms; API integration.
- **Learn while implementing:** Authentication flows; diff presentation; asynchronous progress UI.
- **Optional:** Accessibility testing tools.
#### Implementation checklist
- [ ] **P10-S01:** Implement sign-in, repository connection, dashboard, and task submission.
- [ ] **P10-S02:** Display execution activity, proposed diff, test results, and failure states.
- [ ] **P10-S03:** Add an explicit approval interaction and PR outcome.
- [ ] **P10-S04:** Run a complete controlled task through the stack.
**Validation and completion:** A user can submit a task, inspect results, and approve a PR; rejection and failure paths are visible and tested.
**Main risk:** Integration defects across services or incomplete error handling.

### P11 - LangGraph orchestration
**Effort:** 30 hours | **Dependencies:** P10 | **Priority:** Core
**Objective and deliverable:** LangGraph orchestration.
**Minimum expected expense:** INR 0 locally using mocks; real model access may require approved spending.
#### Prerequisite topic names only
- **Must know:** LangGraph state; nodes; edges; conditional routing; checkpoints.
- **Learn while implementing:** Interruption; resumption; tracing; execution limits.
- **Optional:** Advanced graph composition.
#### Implementation checklist
- [ ] **P11-S01:** Define typed workflow state and node interfaces.
- [ ] **P11-S02:** Implement routing, bounded repair loops, and checkpoint persistence.
- [ ] **P11-S03:** Add interruption, resumption, tracing, and task budgets.
- [ ] **P11-S04:** Integrate the existing Developer flow and verify state transitions.
**Validation and completion:** Checkpoint recovery, bounded loops, and failure transitions pass integration tests without bypassing application authorization.
**Main risk:** Duplicate effects after resumption or excessive model calls.

### P12 - Specialized agents
**Effort:** 25 hours | **Dependencies:** P11 | **Priority:** Core
**Objective and deliverable:** Specialized agents.
**Minimum expected expense:** INR 0 locally using mocks; real model access may require approved spending.
#### Prerequisite topic names only
- **Must know:** Task decomposition; agent state; structured communication; review criteria.
- **Learn while implementing:** Planner constraints; test selection; independent review.
- **Optional:** Agent role specialization.
#### Implementation checklist
- [ ] **P12-S01:** Implement Planner with structured task decomposition.
- [ ] **P12-S02:** Integrate Developer with bounded changes.
- [ ] **P12-S03:** Implement Tester using the controlled execution interface.
- [ ] **P12-S04:** Implement Reviewer with evidence-backed findings and structured output.
**Validation and completion:** Fixture tasks exercise all four roles; unsupported or malformed outputs fail safely; review findings are displayed with evidence.
**Main risk:** Agents repeat work, generate unsupported findings, or inflate cost.

### P13 - Evaluation and workflow improvement
**Effort:** 30 hours | **Dependencies:** P12 | **Priority:** Core
**Objective and deliverable:** Evaluation and workflow improvement.
**Minimum expected expense:** INR 0 locally using mocks; real model access may require approved spending.
#### Prerequisite topic names only
- **Must know:** Benchmark design; regression testing; precision and recall; reproducibility.
- **Learn while implementing:** Paired comparisons; cost measurement; failure classification.
- **Optional:** Statistical confidence intervals.
#### Implementation checklist
- [ ] **P13-S01:** Build a versioned benchmark with repository states, tasks, acceptance criteria, and tests.
- [ ] **P13-S02:** Compare the single-agent baseline with the four-agent workflow under documented conditions.
- [ ] **P13-S03:** Measure completion, acceptance tests, regressions, review accuracy, unnecessary changes, time, tokens, and estimated cost.
- [ ] **P13-S04:** Investigate failures and improve the highest-impact issues.
**Validation and completion:** Both approaches run against the same documented cases; results include failures and limitations without assuming multi-agent superiority.
**Main risk:** Too few benchmark cases or inconsistent model conditions produce misleading conclusions.

### P14 - Security, reliability, and observability
**Effort:** 30 hours | **Dependencies:** P13 | **Priority:** Core
**Objective and deliverable:** Security, reliability, and observability.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Prompt injection; secret management; rate limiting; audit logging.
- **Learn while implementing:** Log redaction; abuse scenarios; backup restoration; operational alerts.
- **Optional:** Distributed tracing.
#### Implementation checklist
- [ ] **P14-S01:** Review the threat model and test repository prompt-injection and path-manipulation cases.
- [ ] **P14-S02:** Harden secrets, permissions, request limits, token budgets, logs, and error handling.
- [ ] **P14-S03:** Verify recovery, cancellation, backup/restore, and operational visibility.
- [ ] **P14-S04:** Document remaining risks and deployment restrictions.
**Validation and completion:** Critical identified issues are resolved or explicitly block public deployment; restore and failure-recovery tests have recorded results.
**Main risk:** Untrusted code execution exceeds the protection of the chosen infrastructure.

### P15 - Deployment and release validation
**Effort:** 25 hours | **Dependencies:** P14 | **Priority:** Core
**Objective and deliverable:** Deployment and release validation.
**Minimum expected expense:** INR 0 for a local controlled demonstration; public hosting and inference are to be verified and approved.
#### Prerequisite topic names only
- **Must know:** CI/CD; HTTPS; deployment environments; database migrations; secrets.
- **Learn while implementing:** Rollback; smoke testing; monitoring; backups.
- **Optional:** Infrastructure as code.
#### Implementation checklist
- [ ] **P15-S01:** Compare current hosting options, free-tier restrictions, isolation capabilities, and costs.
- [ ] **P15-S02:** Prepare staging and the approved deployment environment.
- [ ] **P15-S03:** Configure CI/CD, secrets, migrations, monitoring, backup, and rollback.
- [ ] **P15-S04:** Run deployment smoke tests and verify the documented operating boundary.
**Validation and completion:** The chosen environment passes smoke tests and rollback/restore checks; limitations and actual costs are recorded.
**Main risk:** Free hosting cannot securely support the execution workload.

### P16 - Documentation, portfolio, and interviews
**Effort:** 25 hours | **Dependencies:** P15 | **Priority:** Core
**Objective and deliverable:** Documentation, portfolio, and interviews.
**Minimum expected expense:** INR 0 locally, subject to suitable hardware and service availability.
#### Prerequisite topic names only
- **Must know:** Technical documentation; architecture communication; project storytelling.
- **Learn while implementing:** Benchmark interpretation; technical interview explanations.
- **Optional:** Demonstration video editing.
#### Implementation checklist
- [ ] **P16-S01:** Complete README, architecture, API, security, deployment, and operational documentation.
- [ ] **P16-S02:** Record a demonstration and create resume-ready descriptions using measured results.
- [ ] **P16-S03:** Review AI Engineer and SDE interview questions based on actual implementation decisions.
- [ ] **P16-S04:** Verify final deliverables and outstanding limitations.
**Validation and completion:** A reviewer can follow setup or access the demonstration, understand measured results and limitations, and trace key engineering decisions.
**Main risk:** Portfolio claims exceed what was actually built or measured.

## Milestones and verification

Detailed user-approved exit criteria are maintained in `MILESTONE_CRITERIA.md`. The milestone gates are:

- P01 - Product and architecture planning artifacts reviewed and approved.
- P05 - Single Developer Agent produces reviewable changes against a controlled fixture.
- P06 - Restricted execution, test capture, and cleanup are demonstrated.
- P10 - End-to-end task-to-human-approved-PR journey works against a test repository.
- P12 - Four agents coordinate through validated state and bounded feedback loops.
- P13 - Reproducible single-agent versus multi-agent evaluation is measured and reported.
- P15 - Deployment or controlled demo passes release and operational checks.
- P16 - Portfolio deliverables and evidence-backed claims are complete.

## Testing, evaluation, and deployment strategy

- Unit and contract tests: structured outputs, validation, paths, state transitions, and service interfaces.
- Integration tests: PostgreSQL, Redis, workers, GitHub integration, and workflow checkpoints.
- Security tests: cross-user access, webhook signatures, prompt injection, secret exposure, unsafe paths, denied commands, and sandbox limits.
- End-to-end tests: submission through approval and PR creation, including failure and rejection paths.
- AI evaluation: use versioned repository states, tasks, acceptance criteria, and tests. Compare the same cases for single-agent and four-agent workflows. Report task completion, acceptance-test pass rate, regressions, code review accuracy, unnecessary changes, execution time, tokens, and estimated cost. Include failure cases and limitations; do not assume multi-agent is better.
- Release checks: verify HTTPS, secrets, migrations, monitoring, backup, restore, rollback, and smoke tests in the actual operating environment. Security and reliability begin in earlier phases; P14 consolidates them.

## Documents and handoff

- ROADMAP.md: destination, phase identifiers, dependencies, and completion criteria.
- PROGRESS.md: current phase and step, completed and pending work, actual test evidence, blockers, and next action.
- PHASE_HANDOFF.md: concise next-chat technical context, updated at each phase end.
- PROJECT_CONTEXT.md: product requirements and constraints.
- ARCHITECTURE.md: service boundaries, data flows, and contracts.
- DECISIONS.md: significant decisions and trade-offs.
- INTERVIEW_NOTES.md: project-specific concepts and questions.
- KNOWN_ISSUES.md: confirmed limitations, bugs, and technical debt.

Each handoff records architecture, relevant files and contracts, decisions, completed prerequisites, verified results, outstanding issues, next objectives, and the mandatory learning sequence. Add intermediate checkpoints if a conversation grows too large. Do not copy full conversations or the whole roadmap. If files or repository access are unavailable, request the relevant material. The dedicated Orchestrix ChatGPT Project is a desired organization method, not a confirmed setup.

## Deferred improvements

Advanced code indexing, additional programming languages, multiple production model providers, elaborate frontend features, advanced graph composition, and public execution of untrusted repositories are deferred until justified by the MVP and its evaluation.

## Final deliverables

- [ ] Working frontend, Express API, Python AI engine, and four-agent LangGraph workflow.
- [ ] Repository intelligence, controlled test execution, PostgreSQL persistence, and Redis-backed workers.
- [ ] Human-approved GitHub App integration.
- [ ] Automated tests, reproducible benchmark, and honest single-agent versus multi-agent results.
- [ ] Docker configuration, CI/CD, and a deployment or documented controlled demonstration.
- [ ] Architecture, API, security, deployment, and operational documentation.
- [ ] Professional README, diagrams, demonstration video, and evidence-backed resume descriptions.
- [ ] AI Engineer and SDE interview preparation based on implemented work.

## P02 completion evidence (12 December 2026)

P02-S01 through P02-S03 are complete.

- Repository structure, development instructions, Git initialization, and initial commits created.
- PostgreSQL 18.6 verified locally; the `orchestrix` database was created and queried successfully.
- Redis 7 Alpine configured through Docker Compose; container health check passed and `redis-cli ping` returned `PONG`.
- `.env.example` created; `.env` is excluded by `.gitignore`.
- Prettier, ESLint, Ruff, and pytest tooling configured.
- `npm run check` passed locally. Python test execution is explicitly skipped while no Python test files exist.
- GitHub Actions workflow passed on Ubuntu for commit `8f32c5a`.

Limitation: A complete fresh-machine setup was not independently tested. PostgreSQL and Redis were verified on the development machine; the CI runner verified the code-quality pipeline.
