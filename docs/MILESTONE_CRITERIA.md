# Orchestrix Milestone Exit Criteria

Status: Proposed criteria approved by the user on 6 December 2026

These criteria define evidence required to declare major milestones complete. They do not impose calendar deadlines. Code existing in a repository is not sufficient evidence by itself.

## Completion rules

1. Demonstrate the behavior in a working environment or controlled test fixture.
2. Run relevant tests and checks; record actual results, failures, and accepted limitations.
3. Update project progress, architecture decisions, and known issues before declaring completion.

## Milestones

### P01 — Architecture approved
Product scope, service boundaries, data flow, initial schema, API contract groups, wireframes, threat model, risk register, milestone criteria, benchmark plan, and architecture decisions are documented and reviewed. Planning artifacts are not claims that implementation or security testing has occurred.

### P05 — Single Developer Agent
The agent accepts a task and repository context, produces a structured implementation proposal and code changes, handles model/provider failures, and produces reviewable output against a controlled fixture.

### P06 — Controlled execution
Generated changes run in a disposable restricted environment. Tests execute with resource limits and timeouts. Results and failures are captured, and cleanup is verified. Isolation limitations are documented.

### P10 — End-to-end MVP
A user can authenticate, connect an authorized repository, submit a task, monitor execution, inspect diffs and test evidence, approve or reject changes, and create a GitHub pull request only after explicit approval. The flow is demonstrated against a test repository, including rejection and failure paths.

### P12 — Multi-agent workflow
Planner, Developer, Tester, and Reviewer coordinate through validated shared state. Agent handoffs, bounded feedback loops, retries, and failure handling are demonstrated.

### P13 — Objective evaluation
Versioned benchmark cases execute reproducibly. Single-agent and multi-agent workflows are compared using measured quality, reliability, time, and cost metrics. Results include failures and limitations; no assumption is made that multi-agent is inherently better.

### P15 — Deployment validation
The deployed application or controlled demonstration passes release checks for authentication, authorization, execution isolation, secrets handling, reliability, observability, recovery, and operational limits. Smoke tests and operating instructions are recorded.

### P16 — Portfolio completion
Documentation, architecture diagrams, demonstration, setup instructions, benchmark evidence, known limitations, resume claims, and interview preparation are complete. Claims are supported by measured or demonstrated work.

## Evidence discipline

- A milestone remains incomplete if a critical user journey or required security check has not been demonstrated.
- A mitigation is not considered validated merely because it is documented.
- Benchmark measurements remain pending until the benchmark is actually run.
- Record accepted residual risks and deferred scope explicitly.
