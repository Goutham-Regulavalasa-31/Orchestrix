# Orchestrix - Initial Architecture

Status: P01 planning baseline | Last updated: 6 December 2026

This document brings together the architecture recorded in `ROADMAP.md`, `PROJECT_CONTEXT.md`, and decisions D-008 through D-010. It describes the intended design, not implemented or tested functionality. Detailed contracts, deployment configuration, and security controls remain to be designed and validated during implementation.

## Service boundaries

| Component | Planned responsibility |
|---|---|
| Next.js web app | Display projects, tasks, progress, diffs, test results and approvals; call the Express API. |
| Express application API | Authenticate and authorize users; manage application data, tasks, approvals and GitHub operations. |
| PostgreSQL | Durable source of truth for application data and execution results. |
| Redis Streams | Coordinate asynchronous background jobs; it is not the durable source of truth for application state. |
| Python AI engine | Process repository context and execute the AI workflow; FastAPI is part of the planned stack. |
| LangGraph | Coordinate typed workflow state, agent steps and bounded feedback loops when introduced in P11. |
| Controlled sandbox | Run repository code, dependency scripts and tests in a disposable, restricted environment. |
| GitHub App | Access authorized repositories and create pull requests after valid human approval. |

Start with a modular architecture and separately runnable processes where useful. The exact internal interfaces and deployment topology remain open.

```mermaid
flowchart TD
    U[User] --> W[Next.js web app]
    W --> A[Express API]
    A --> P[PostgreSQL]
    A --> Q[Redis Streams]
    Q --> E[Python AI engine]
    E --> S[Controlled sandbox]
    E --> R[Durable results]
    R --> P
    A --> G[GitHub App]
```

The diagram is a logical overview. The exact worker-to-storage interface and secure credential flow are deferred; it does not grant the worker unrestricted database access.

## Task flow

1. The user submits a task and selects an authorized project and repository in the web app.
2. Express validates the request, identity, permissions and repository association, then persists the task in PostgreSQL.
3. Background work is dispatched through Redis Streams. The API returns `202 Accepted` and a task ID. Reliable database-to-queue dispatch and recovery are deferred to P08.
4. The Python worker processes repository context and produces proposed changes. Repository content and model output are untrusted.
5. Repository code, dependency scripts and tests run through a controlled sandbox. Test results, failures and review evidence are collected and persisted.
6. The web app initially polls Express for status and displays available changes, results and review findings.
7. An authorized person inspects and approves or rejects a specific execution. Express validates permissions and state before a GitHub PR operation. A PR must correspond to the approved changes; automatic merging is excluded.

Failures, cancellation, retries, duplicate delivery and rejection require explicit handling. Exact transition rules and recovery behavior remain implementation decisions.

## Initial data model

The nine planned entities are `users`, `organizations`, `memberships`, `projects`, `repositories`, `tasks`, `executions`, `reviews`, and `approvals`. A task may have multiple execution attempts; reviews and approval decisions are associated with an execution. Projects have authorized members and repository associations. The precise ownership relationships, cardinalities, keys, constraints, indexes and migrations are deferred to P07; this is not a finalized database schema.

## API overview

Express owns these initial API groups:

| Group | Intended operations |
|---|---|
| Authentication | Register, log in, log out and retrieve the current user. |
| Organizations and projects | Create/list organizations and projects, retrieve a project and manage members. |
| Repositories | List, connect and disconnect project repositories. |
| Tasks | Submit, list, retrieve, update and request cancellation of tasks. |
| Executions and reviews | List task executions, retrieve an execution and list its reviews. |
| Approvals and GitHub | Approve or reject an execution, retrieve its PR outcome and receive GitHub webhooks. |

Task submission returns `202 Accepted` with a task ID. All protected operations require backend authorization. Exact routes, payloads, response schemas, error handling, role permissions and webhook contracts remain to be finalized in the relevant implementation phases.

## Workflow stages

The target workflow includes planning, implementation, testing, review, bounded revision, human approval and PR creation. Failure, cancellation and rejection are additional outcomes. Build the initial single-Developer workflow in P05, controlled execution in P06, and the integrated end-to-end slice through P10; add LangGraph orchestration in P11 and specialized Planner, Developer, Tester and Reviewer agents in P12. The full multi-agent workflow is a target, not an existing capability.

## Trust and security boundaries

- Express enforces identity, project membership and role permissions; frontend visibility is not authorization.
- Repository files, model output, tool output and test output are untrusted. Restrict tools, paths and access to secrets.
- Run repository code and dependency scripts only in controlled disposable environments with resource and time limits. Docker alone does not establish sufficient isolation for hostile code.
- Use least-privilege GitHub access and require explicit human approval before creating a PR. Bind approval to the specific proposed changes and handle repeated requests safely.
- These are planned safeguards, not evidence that controls are implemented or validated. See `THREAT_MODEL.md` and `RISK_REGISTER.md` for threats, risks and phase ownership.

## Deferred decisions

- Authentication/session mechanism, role-permission matrix, detailed API schemas and database constraints: P07.
- Durable dispatch, idempotency, retries, cancellation and recovery semantics: P08.
- Sandbox technology and isolation strength: P06 and P14-P15.
- Model provider, privacy review, configuration and usage limits: P03 and later evaluation/deployment phases.
- LangGraph checkpoint persistence and recovery: P11-P12.
- Deployment provider and public execution policy: P15.

See `DECISIONS.md` for approved decisions and `PHASE_HANDOFF.md` for the current project state.
