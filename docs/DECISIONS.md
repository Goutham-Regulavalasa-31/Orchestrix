# Orchestrix Decisions

Last updated: 6 December 2026

## D-001 — Initial product audience

- **Status:** Approved
- **Decision:** Support individual developers and small development teams initially.
- **Consequences:** Define project membership and role-based authorization. Proposed roles are Project Owner, Administrator, Developer, and Viewer. Enforce permissions on the backend.

## D-002 — Initial repository provider

- **Status:** Approved
- **Decision:** Support GitHub only in the initial scope.
- **Consequences:** Use a GitHub App, least-privilege repository authorization, verified webhooks, isolated branches, and human-approved pull request creation. GitLab and Bitbucket are deferred.

## D-003 — Code execution model

- **Status:** Approved
- **Decision:** Use controlled, isolated execution environments.
- **Consequences:** Require non-root execution, restricted tools and networking, resource limits, timeouts, secret protection, and cleanup. Docker alone is not treated as proof of hostile-code isolation. Public execution limits must be documented and verified.

## D-004 — Initial repository language and framework scope

- **Status:** Approved as part of P01-S01
- **Decision:** Focus initially on JavaScript and TypeScript repositories, particularly Node.js and Express.
- **Consequences:** Other language ecosystems are deferred until justified by the MVP and evaluation.

## D-005 — Supported development task types

- **Status:** Approved as part of P01-S01
- **Decision:** Support both new feature development and existing-code improvement.
- **Examples:** Build an authentication module; fix a bug; refactor code; improve security or maintainability.

## D-006 — Agent roles and product vision

- **Status:** Approved as part of P01-S01
- **Decision:** The intended multi-agent product includes Planner, Developer, Tester, and Reviewer agents coordinated by an orchestrator.
- **Consequences:** The Planner decomposes requirements; the Developer generates changes; the Tester executes tests and reports failures; the Reviewer provides evidence-backed findings and suggestions. The orchestrator routes work and manages bounded feedback loops. The roadmap intentionally builds a single-Developer end-to-end MVP before the specialized four-agent workflow in P11-P12.

## D-007 — Human approval and pull request boundary

- **Status:** Approved as part of P01-S01 and consistent with the master roadmap
- **Decision:** Explicit human approval is required before GitHub pull request creation. Automatic merging is excluded.
- **Consequences:** Users must be able to inspect proposed changes and supporting test/review evidence before approving or rejecting them.


## D-008 — Initial application architecture and service boundaries

- **Status:** Approved in P01-S02
- **Decision:** Use a Next.js web app, Express application API, Python/FastAPI AI engine, LangGraph for workflow orchestration, PostgreSQL for durable application state, Redis Streams for asynchronous job coordination, a controlled sandbox for code execution, and a GitHub App for repository integration.
- **Consequences:** Express owns authentication, authorization, application APIs, and approval enforcement. Python workers execute AI workflows. Begin with a modular architecture rather than prematurely splitting the product into many independently operated microservices. Use status polling initially; revisit push-based updates if needed.

## D-009 — Initial data model and API contract structure

- **Status:** Approved as an initial design in P01-S02
- **Decision:** Start with nine relational entities: `users`, `organizations`, `memberships`, `projects`, `repositories`, `tasks`, `executions`, `reviews`, and `approvals`. Organize API contracts into authentication, organizations/projects, repositories, tasks, executions/reviews, and approvals/GitHub webhooks.
- **Consequences:** A task may have multiple execution attempts; reviews and approval decisions are associated with an execution. Task submission is asynchronous and returns `202 Accepted` with a task ID. Exact endpoint schemas, database constraints, and migrations will be finalized during implementation.

## D-010 — Agent workflow and implementation sequence

- **Status:** Approved in P01-S02
- **Decision:** The target workflow uses LangGraph to coordinate Planner, Developer, Tester, and Reviewer agents through typed/validated shared workflow state, checkpoints, and bounded feedback loops. PostgreSQL remains the durable source of truth; Redis Streams coordinates background jobs.
- **Consequences:** Build a single-Developer end-to-end MVP first (P05), add LangGraph orchestration in P11, and add specialized agents in P12. Agents do not receive unrestricted database access or uncontrolled direct messaging. Human approval remains mandatory before PR creation.


## ADR review summary (P01-S04)

The existing stable decision IDs D-001 through D-010 are the project's initial ADR log. Their statuses remain as recorded above; this summary makes the context, alternatives considered, and consequences explicit for the P01-S04 review. The user explicitly approved this consolidated ADR set on 6 December 2026.

| ADR | Decision area | Current status | Main alternative deferred/rejected |
|---|---|---|---|
| D-001 | Initial audience and roles | Approved | Consumer-scale/public multi-tenant scope |
| D-002 | GitHub as initial provider | Approved | GitLab/Bitbucket and multiple providers |
| D-003 | Controlled code execution | Approved | Running repository code directly in the application host |
| D-004 | JavaScript/TypeScript, Node.js/Express focus | Approved | Supporting many languages/frameworks from day one |
| D-005 | Feature development and existing-code improvement | Approved | Restricting product to bug fixing only |
| D-006 | Planner, Developer, Tester, Reviewer target roles | Approved | One general-purpose agent as the final product architecture |
| D-007 | Human approval before PR; no auto-merge | Approved | Autonomous PR creation/merging without explicit approval |
| D-008 | Next.js + Express + Python/FastAPI + LangGraph + PostgreSQL + Redis Streams + sandbox + GitHub App | Approved | Prematurely splitting every component into independent microservices; synchronous long-running requests |
| D-009 | Nine initial relational entities and grouped REST API contracts | Approved as initial design | Unstructured storage or direct frontend-to-database access |
| D-010 | Structured shared workflow state, checkpoints and bounded orchestration; single-agent MVP first | Approved | Uncontrolled direct agent messaging or building all agents before the end-to-end MVP |

### ADR rationale and consequences

- **D-001:** Individual developers and small teams are the initial users. This keeps the product's collaboration and permission model meaningful without requiring enterprise-scale administration at the outset. Consequence: project membership and backend role checks are required.
- **D-002:** GitHub is the only initial repository provider. This concentrates integration effort on one provider and its GitHub App model. Consequence: other providers are deferred behind a future provider abstraction if justified.
- **D-003:** Repository code runs only in controlled execution environments. Direct execution on the application host is unacceptable for untrusted code. Consequence: sandbox isolation, resource limits, secret handling, and cleanup are core engineering requirements; Docker alone is not proof of strong isolation.
- **D-004:** Initial language/framework support is JavaScript/TypeScript, especially Node.js/Express. This narrows repository parsing, fixtures, and test execution. Consequence: additional ecosystems require separate evaluation before support is claimed.
- **D-005:** The product supports both feature development and improvements to existing code. A bug-fixing-only product would not satisfy the approved product vision. Consequence: task intake and evaluation must cover both categories.
- **D-006:** The target product has specialized Planner, Developer, Tester, and Reviewer responsibilities. Consequence: orchestration and structured handoffs are needed, but implementation is deliberately staged after a single-Developer MVP.
- **D-007:** Human approval is required before PR creation, and automatic merging is excluded. Consequence: approval state, reviewer evidence, authorization checks, and an auditable decision must precede the GitHub write operation.
- **D-008:** The architecture separates user-facing application responsibilities from AI workflow execution and untrusted code execution. A modular architecture is preferred initially to reduce operational overhead. Consequence: service contracts and durable state boundaries must be explicit; status polling is the initial UI update strategy.
- **D-009:** The nine-entity schema and API groups provide an initial relational foundation without pretending every constraint is finalized. Consequence: exact migrations, constraints, request/response schemas, and transition rules are completed during implementation.
- **D-010:** Agents coordinate through typed/validated shared workflow state and checkpoints, not unrestricted database access or uncontrolled messages. Consequence: retry limits, state validation, persistence, and recovery must be designed into orchestration.

### Review notes and deferred decisions

The following are intentionally not finalized in P01 and should be decided in the relevant implementation phase with evidence:

- Authentication/session mechanism and exact token/cookie handling (P07).
- Exact database constraints, indexes, migrations, and task-state transition rules (P07–P08).
- Transactional outbox or another reliable DB-to-queue dispatch strategy (P08).
- Exact sandbox technology and whether it provides sufficient isolation for the intended threat model (P06, P14–P15).
- Model provider, model version, context strategy, and spending limits after current availability/cost checks (P03, P13, P15).
- Exact LangGraph checkpoint persistence configuration and recovery semantics (P11–P12).
- Deployment provider and public-execution policy (P15).

Do not silently treat these deferred choices as already approved. Create a new stable ADR when a material decision is made; do not reuse or renumber existing IDs.
