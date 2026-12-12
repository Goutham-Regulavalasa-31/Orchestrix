# Orchestrix Project Context

Status: P01 and P02 complete; P03 awaiting explicit approval
Last updated: 12 December 2026

## Product vision

Orchestrix is an AI-powered multi-agent software engineering platform that transforms natural-language development requirements into structured implementation plans, generates code, executes tests, identifies bugs, reviews code quality, and iteratively improves proposed changes through coordinated AI agents.

Developers and teams can connect authorized GitHub repositories, monitor agent activities, inspect code changes and test evidence, and approve changes before GitHub pull request creation.

## Initial users

The initial audience is individual developers and small development teams.

Proposed project roles:

- **Project Owner:** manages the project, members, repositories, and approvals.
- **Administrator:** manages project members and permitted project settings.
- **Developer:** submits tasks, inspects results, and reviews proposed changes.
- **Viewer:** views task history, progress, and results.

Authorization must be enforced by the backend. Authentication alone does not grant access to every project or repository.

## Supported initial scope

- Repository provider: GitHub only.
- Languages: JavaScript and TypeScript.
- Initial frameworks: Node.js and Express.
- Task types: new feature development and existing-code improvement, including bug fixes, refactoring, and security or maintainability improvements.
- AI capabilities: requirement planning, code generation, test execution, code review, and actionable improvement suggestions.
- Execution: controlled, isolated environments.
- Change delivery: human approval is required before GitHub pull request creation.
- Automatic merging is not part of the product workflow.

## Intended agent responsibilities

- **Planner Agent:** interprets requirements, decomposes work into smaller tasks, identifies dependencies, and produces a structured implementation plan.
- **Developer Agent:** uses repository context and the implementation plan to generate or modify code and produce reviewable changes.
- **Tester Agent:** identifies relevant tests, executes them through the controlled execution interface, and reports failures and evidence.
- **Reviewer Agent:** evaluates implementation quality, identifies potential problems, and provides actionable, evidence-backed suggestions.
- **Orchestrator:** routes work, manages shared workflow state, applies bounded repair loops, and coordinates interruption, resumption, and failure handling.

The initial end-to-end MVP may establish a single-Developer workflow first. The complete specialized four-agent workflow is a later roadmap milestone (P11-P12), not a claim that all agents are already implemented.

## Initial architecture (P01-S02 approved)

- **Web application:** Next.js, React, and Tailwind CSS.
- **Application API:** Node.js/Express owns authentication, authorization, application APIs, task persistence, and approval enforcement.
- **AI execution:** Python/FastAPI workers run the AI workflow; LangGraph coordinates agent steps when introduced.
- **Durable data and jobs:** PostgreSQL is the durable source of truth. Redis Streams coordinates asynchronous background jobs. Start with task-status polling from the web app.
- **Execution:** Generated code and repository tests run through a controlled sandbox, not directly on the application host.
- **Repository integration:** GitHub App with least-privilege access; PR creation only after explicit human approval.
- **Architecture style:** Begin with a modular architecture and separately runnable processes where useful; avoid premature microservices.

### Initial database entities

`users`, `organizations`, `memberships`, `projects`, `repositories`, `tasks`, `executions`, `reviews`, and `approvals`. A task can have multiple execution attempts. Reviews and approval decisions are associated with an execution. Exact constraints, indexes, and migrations are implementation details to finalize later.

### Initial API contract groups

- Authentication: register, login, logout, current-user lookup.
- Organizations/projects: create/list organizations, manage members, create/list projects, retrieve project.
- Repositories: list/add project repositories and remove repository connection.
- Tasks: submit/list/retrieve/update/cancel tasks.
- Executions/reviews: list task executions, retrieve execution, list execution reviews.
- Approvals/GitHub: approve/reject an execution, retrieve its PR outcome, receive GitHub webhooks.

Task submission is asynchronous and returns `202 Accepted` with a task ID. Express must validate identity, project membership/role, repository association, and request data; hiding UI controls is not authorization.

### Agent workflow implementation sequence

The target system uses LangGraph to coordinate Planner, Developer, Tester, and Reviewer through validated shared workflow state, checkpoints, and bounded feedback loops. The initial end-to-end MVP deliberately builds a single Developer workflow first (P05), then LangGraph orchestration (P11), then specialized agents (P12). PostgreSQL stores durable application/workflow results; Redis Streams coordinates background work. Agents do not receive unrestricted database access or uncontrolled direct messaging.

## Proposed task lifecycle

Primary path:

1. `TASK_SUBMITTED` â€” user submits a development requirement.
2. `PLANNING` â€” requirements are decomposed into a structured plan.
3. `IMPLEMENTING` â€” Developer agent proposes code changes.
4. `TESTING` â€” approved test commands run in the controlled execution environment.
5. `REVIEWING` â€” implementation is assessed and findings are recorded.
6. `REVISION` â€” actionable findings may be routed back for bounded changes and re-validation.
7. `AWAITING_APPROVAL` â€” user inspects the plan, diff, test evidence, and review findings.
8. `PR_CREATED` â€” after explicit approval, the approved change is committed to an isolated branch and a pull request is created.

Additional failure, cancellation, and rejection outcomes must be modeled. Exact state-transition rules, retry policy, and persistence details are deferred to the relevant implementation phases, particularly P07-P08. Creating a pull request does not mean merging it.

## MVP acceptance criteria

- **AC-01:** Users can authenticate and access only authorized projects.
- **AC-02:** Project owners can connect authorized GitHub repositories.
- **AC-03:** Teams can collaborate with role-based permissions.
- **AC-04:** Users can submit feature-development and code-improvement tasks.
- **AC-05:** The system can analyze relevant repository context.
- **AC-06:** AI can generate reviewable code changes.
- **AC-07:** Changes execute inside controlled environments.
- **AC-08:** Test results and execution failures are recorded and visible.
- **AC-09:** Code review findings and improvement suggestions are available.
- **AC-10:** Users can inspect and reject proposed changes.
- **AC-11:** Pull request creation requires explicit human approval.
- **AC-12:** Task history, execution results, and approvals persist.

AC-09 describes the intended product capability. The complete four-agent workflow is scheduled for P11-P12; the first end-to-end MVP is built earlier.

## Explicit MVP exclusions / deferred scope

- GitLab and Bitbucket integrations.
- Python, Java, C++, Go, and other repository-language support as development targets.
- Automatic pull-request merging.
- Unrestricted execution of arbitrary public repositories or code.
- Advanced IDE integrations.
- Advanced code indexing.
- Multiple production LLM providers.
- Advanced analytics and elaborate dashboards.

## Security and trust principles

- Repository content and model output are untrusted inputs.
- GitHub access must be authorized and least-privileged.
- Sensitive files and secrets must be protected from generated changes and logs.
- Execution must use controlled environments with non-root execution, restricted tools and networking, resource limits, timeouts, secret protection, and cleanup.
- Docker alone is not proof of isolation from hostile code.
- No automatic merging; human approval is required before pull request creation.

## Scope boundary

This document records the approved product definition from P01-S01. The initial service boundaries, data flow, nine-entity schema, API contract groups, and agent workflow approach were approved in P01-S02 and are summarized in `docs/ARCHITECTURE.md`. Detailed endpoint schemas, database constraints, and state-transition rules remain for implementation. Early frontend wireframes and the threat model were reviewed in P01-S03; risks, milestones, benchmark cases, and architecture decision records were completed in P01-S04.


## P01-S03 approved artifacts (6 December 2026)

- `WIREFRAMES.md` contains the approved initial navigation, MVP screens, key interactions, primary user journey, screen priorities, and open UI implementation details.
- `THREAT_MODEL.md` contains the initial asset inventory, trust boundaries, 15 qualitative threats, planned mitigations, primary ownership/phase mapping, security validation plan, residual risks, and deferred security decisions.
- The user reviewed and approved both documents. They remain design/planning artifacts; no security control is claimed as implemented or tested.

## P01-S04 completed

Record a practical risk register, milestone exit criteria without fixed calendar dates, initial reproducible benchmark case specifications, and reviewed architecture decision records. Benchmark measurements must remain pending until the cases are actually executed. Keep risks and mitigations traceable to the phases responsible for addressing them.

## P01-S04 risk register (6 December 2026)

- The user approved the initial project risk register in `RISK_REGISTER.md`. It records 15 project risks across scope/schedule, AI quality, prompt injection, sandbox isolation, repository intelligence, model availability/cost, job reliability, GitHub integration, data/application security, multi-agent complexity, infrastructure, evaluation, dependency execution, and architecture rework.
- Likelihood and impact ratings are qualitative planning estimates, not measured probabilities. All risks remain open until implementation and relevant validation evidence exist.
- `THREAT_MODEL.md` remains the detailed security-threat reference; `RISK_REGISTER.md` tracks project-level prioritization and phase ownership.
- P01-S04 deliverables are complete and approved: risk register, milestone exit criteria, benchmark specifications, and ADR review. Benchmark measurements remain pending until executed in P13.


## P01-S04 milestone exit criteria approved (6 December 2026)

The user approved milestone completion gates for P01, P05, P06, P10, P12, P13, P15, and P16. Detailed criteria and evidence discipline are recorded in `MILESTONE_CRITERIA.md`. Completion requires demonstrated behavior, relevant test/check results, and updated documentation; code existing alone is insufficient. No fixed calendar dates are assigned. Benchmark claims must remain pending until runs are performed.


## P01-S04 benchmark plan approved (6 December 2026)

The user approved the five benchmark categories and fair-comparison methodology. `BENCHMARK_PLAN.md` specifies B01 feature development, B02 bug fixing, B03 refactoring, B04 security improvement, and B05 ambiguous/adversarial handling. It records prompts, acceptance criteria, expected checks, fixture plan, comparison controls, metrics, and required run metadata. Benchmark fixture repositories and immutable commit SHAs, the evaluation harness, and all measurements remain pending P13. No benchmark performance claims are currently available.

## P01-S04 architecture decision review

`DECISIONS.md` contains the stable initial decision set D-001 through D-010. The P01-S04 review adds a consolidated index, rationale, alternatives, consequences, and implementation decisions intentionally deferred to later phases. The user explicitly approved the consolidated ADR set D-001â€“D-010 on 6 December 2026. Decisions intentionally deferred to later implementation phases remain open and must not be treated as approved.


## P01 phase completion (6 December 2026)

P01-S01 through P01-S04 are complete as product-scope and architecture planning. The user approved the consolidated ADR set D-001â€“D-010. See `PHASE_HANDOFF.md` for the next-phase handoff. No application code, software tests, benchmark measurements, or security-control validation are claimed as complete. P02 is not started and requires explicit user approval.

## P02 local environment established (12 December 2026)

The repository structure and local development tooling have been established.

- Node.js 24.12.0 and npm 11.6.2.
- Python 3.13.5 with a root `.venv`.
- PostgreSQL 18.6 running as a native Windows service; local `orchestrix` database created and connection verified.
- Redis 7 Alpine running through Docker Compose, bound to localhost with persistent storage.
- `.env.example` documents local connection variables; actual `.env` files are excluded from Git.
- Prettier, ESLint, Ruff, and pytest are configured.
- Root `npm run check` combines formatting, linting, and Python test discovery.
- GitHub Actions CI passed on Ubuntu for commit `8f32c5a`.

These are development-environment foundations, not application implementation or proof of production-grade isolation. No application functionality or application test coverage is claimed as complete.