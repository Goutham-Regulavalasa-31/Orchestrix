# Orchestrix — Initial Threat Model

Status: Reviewed and approved as an initial planning artifact in P01-S03  
Last updated: 6 December 2026

## 1. Purpose and scope

This initial threat model identifies important assets, trust boundaries, threats, and planned mitigations for the Orchestrix MVP. It is an architecture-level planning artifact, not a security audit, penetration test, or proof that controls have been implemented.

In scope:
- User accounts, sessions, organizations, projects, and membership permissions.
- GitHub App installation access, repository content, webhooks, branches, and pull requests.
- Task descriptions, repository files, model prompts/responses, generated patches, test output, and review findings.
- PostgreSQL, Redis Streams, Python workers, LangGraph workflow state, and sandbox execution.
- Logs, artifacts, secrets, and operational resources.

## 2. Assets to protect

| Asset | Security objective |
|---|---|
| User credentials and sessions | Prevent account takeover and session theft |
| Project/task data | Confidentiality, integrity, and authorized access |
| GitHub installation credentials | Prevent unauthorized repository operations |
| Repository source and generated diffs | Preserve confidentiality and integrity |
| Workflow state and execution records | Prevent tampering, loss, and cross-task leakage |
| Sandbox host and worker environment | Contain untrusted code and prevent host compromise |
| Logs and artifacts | Prevent secret leakage and unauthorized disclosure |
| Availability and model/compute budget | Prevent abuse and uncontrolled resource consumption |

## 3. Trust boundaries

1. **Browser/user to Express API:** all client input and requests are untrusted. Express must authenticate and authorize every protected operation.
2. **Express API to internal services and data stores:** service identities and permissions must be scoped; internal services should not receive unrestricted database or infrastructure access.
3. **Repository/model boundary:** repository files, issues, comments, dependency metadata, test output, and model-generated content are untrusted data. They must not override trusted system policy or security controls.
4. **Worker to sandbox boundary:** generated code and repository commands execute in a disposable, restricted environment, not on the application host.
5. **Orchestrix to GitHub boundary:** repository access and externally visible actions require least privilege, verified events, and explicit approval for PR creation.
6. **Secrets and observability boundary:** credentials must not be included in prompts, task output, logs, diffs, or user-visible errors.

## 4. Initial threat register

Ratings are qualitative planning estimates: Likelihood (L/M/H), Impact (L/M/H). Priority is a planning order, not a measured risk score. Owners indicate the component primarily responsible for implementing the control.

| ID | Threat / scenario | Likelihood | Impact | Priority | Planned mitigation | Primary owner / phase |
|---|---|---|---|---|---|---|
| T-01 | Broken object-level authorization lets a user read or modify another project's tasks or executions | M | H | Critical | Enforce project membership and role checks on every API operation; test cross-user access denial; avoid trusting IDs supplied by the client | Express API / P07 |
| T-02 | Forged, stolen, or mishandled authentication credentials allow account/session takeover | M | H | High | Secure password handling, appropriate session/token storage, rate limiting, secure transport, session invalidation, and secret redaction | Express API / P07, P14 |
| T-03 | Prompt injection in repository files, issues, comments, or test output attempts to override agent policy or exfiltrate secrets | H | H | Critical | Treat retrieved content as untrusted data; isolate instructions from data; restrict tools and permissions; do not expose secrets to model context; validate tool actions and outputs | AI engine / P03-P05, P11-P14 |
| T-04 | Malicious or defective model output creates unsafe, unauthorized, or out-of-scope code changes | H | H | Critical | Validate structured output and patches; enforce allowed paths/change limits; run tests and review; require human inspection and approval | AI engine / P05, P13-P14 |
| T-05 | Repository code or dependency scripts compromise the worker or host during execution | M | H | Critical | Disposable sandbox; non-root user; restricted filesystem, network, capabilities and tools; resource/time limits; cleanup; assess stronger isolation before public hostile-code execution | Sandbox / P06, P14-P15 |
| T-06 | Path traversal or malicious archive/repository paths access files outside the intended workspace | M | H | High | Canonicalize and validate paths; reject traversal and unsafe symlinks; constrain operations to an isolated workspace; add adversarial fixtures | Repository intelligence / P04-P06 |
| T-07 | Secrets are copied into model prompts, generated diffs, test output, logs, or artifacts | M | H | Critical | Secret scanning/redaction; exclude sensitive repository files; use short-lived scoped credentials; avoid injecting secrets into execution; restrict artifact/log access | API, AI, sandbox / P04-P06, P09, P14 |
| T-08 | Excessive CPU, memory, disk, network, retries, or model calls cause denial of service or unexpected cost | H | M-H | High | Per-task budgets; timeouts; resource quotas; bounded retries; concurrency limits; request rate limits; cancellation and monitoring | API, workers, sandbox / P03, P06, P08, P14 |
| T-09 | Forged or replayed GitHub webhook triggers unauthorized or duplicate processing | M | H | High | Verify webhook signatures; validate event/repository association; add delivery/replay/idempotency handling; reject malformed events | GitHub integration / P09 |
| T-10 | Excessive GitHub App permissions or leaked installation credentials enable unauthorized repository access or writes | M | H | Critical | Least-privilege installation permissions; secure secret storage; short-lived installation tokens; rotation; audit sensitive operations | GitHub integration / P09, P14 |
| T-11 | Approval bypass, stale approval, or duplicate request creates a PR for unapproved or changed code | M | H | Critical | Server-side authorization and state checks; bind approval to a specific execution/diff; make operation idempotent; create PR only after recorded approval; audit action | Express/GitHub / P07-P09 |
| T-12 | Cross-task workflow/checkpoint mix-up exposes data or applies one task's state to another | M | H | High | Scope state and checkpoint identifiers to task/execution; validate ownership and schema; isolate worker context; test concurrent tasks and retries | AI engine/workers / P08, P11, P14 |
| T-13 | Sensitive data leaks through verbose logs, error messages, or downloadable artifacts | M | H | High | Structured logging with redaction; bounded output; access controls and retention policy; avoid logging tokens, passwords, or private keys | All services / P06-P08, P14 |
| T-14 | Redis outage, worker crash, or duplicate delivery loses work or creates inconsistent task state | M | M-H | High | Persist task before dispatch; durable status in PostgreSQL; idempotent consumers; bounded retry/recovery; test crash and duplicate-delivery paths | API/workers / P07-P08 |
| T-15 | Malicious dependency/package lifecycle scripts execute during install or tests | M | H | High | Treat package installation as untrusted execution; sandbox it; control network access and package sources where feasible; resource limits and disposable workspace | Sandbox / P06, P14 |

## 5. Security requirements and design rules

- Never rely on frontend visibility or client-supplied identifiers as authorization.
- Treat repository content, model output, tool output, and test output as untrusted.
- Do not provide agents with unrestricted database, filesystem, network, or GitHub credentials.
- Keep secrets out of prompts, generated changes, logs, and artifacts wherever possible.
- Execute repository code and dependency scripts only in a controlled disposable environment.
- Do not claim Docker alone guarantees isolation from hostile code.
- Require explicit human approval before creating a pull request; never automatically merge.
- Bound execution time, memory, disk, network, retries, concurrency, and model usage.
- Record security-sensitive actions and approval decisions in durable audit records.
- Make retries and external side effects idempotent where possible.

## 6. Validation plan by roadmap phase

| Phase | Security validation focus |
|---|---|
| P04 | Path traversal, symlinks, sensitive-file exclusion, context-size bounds, secret redaction |
| P05 | Malformed patches, unauthorized paths, excessive changes, untrusted model output |
| P06 | Denied commands, network restrictions, non-root execution, timeouts, resource exhaustion, cleanup, secret exposure |
| P07 | Authentication, authorization, cross-project access denial, invalid state transitions, audit events |
| P08 | Duplicate messages, worker crash/recovery, cancellation, idempotency, state consistency |
| P09 | Webhook signature/replay checks, least privilege, approval enforcement, duplicate PR prevention |
| P13-P14 | Adversarial evaluation, threat regression tests, observability, reliability and security hardening |
| P15 | Deployment configuration, secret handling, network exposure, isolation assumptions, release checks |

## 7. Residual risks and limitations

- This is an initial architecture-level threat model; it is not exhaustive.
- Qualitative ratings must be revisited as implementation details and deployment topology become known.
- Container configuration alone may not provide an adequate security boundary for hostile public repositories. Public execution must remain disabled or tightly controlled until isolation has been independently assessed.
- Model providers may retain or process submitted data under their own terms; provider selection and data-handling review are required before sending private repository content.
- Dependency supply-chain risk cannot be eliminated solely through code review or tests.

## 8. Open decisions for later phases

- Exact authentication/session mechanism and cookie policy.
- Detailed role-permission matrix.
- Sandbox technology and whether stronger isolation than standard containers is required.
- Network allowlist/denylist and package installation policy.
- Secret scanning/redaction tooling and artifact retention policy.
- Model provider data retention, privacy, and regional requirements.
- Audit log retention and operational alert thresholds.
