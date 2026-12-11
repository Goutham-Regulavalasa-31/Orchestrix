# Orchestrix Risk Register

Status: Initial register approved by the user | Last updated: 6 December 2026

## Purpose and rating method

This register tracks project-level risks that could prevent Orchestrix from becoming a working, secure, and deployable product. Detailed security threat scenarios remain in `THREAT_MODEL.md`; this register summarizes the broader project risks and links them to mitigation phases.

- **Likelihood:** Low, Medium, or High (initial qualitative estimate).
- **Impact:** Low, Medium, High, or Critical (initial qualitative estimate).
- **Priority:** Initial qualitative triage based on likelihood and impact; it is not a calculated probability or quantitative risk score.
- **Owner:** The phase primarily responsible for implementing or validating the mitigation. Ownership may be refined as the team and codebase develop.
- **Status:** Open until mitigation is implemented and relevant validation evidence exists. Documentation alone does not close a risk.

## Risk register

| ID | Category | Risk | Likelihood | Impact | Priority | Mitigation and responsible phase(s) | Initial status |
|---|---|---|---|---|---|---|---|
| R-01 | Scope / schedule | Scope grows beyond the available six-month planning window. | High | High | Critical | Protect MVP acceptance criteria; defer optional integrations, languages, analytics, and IDE features. Review scope at each phase. All phases. | Open |
| R-02 | AI quality | Generated code is incorrect, incomplete, insecure, or introduces regressions. | High | High | Critical | Validate patches, run relevant tests, inspect review findings, preserve evidence, and require human approval. P05-P06, P13-P14. | Open |
| R-03 | AI security | Malicious repository content or task text manipulates the model through prompt injection. | High | High | Critical | Treat repository content and model output as untrusted; separate trusted instructions from data; restrict tools and permissions; test adversarial fixtures. P03-P05, P11-P14. | Open |
| R-04 | Execution security | Sandbox isolation is insufficient against hostile code or dependencies. | Medium | Critical | Critical | Use disposable restricted environments, non-root execution, resource limits, timeouts, restricted networking, secret protection, cleanup, and an explicit isolation assessment. P06, P14-P15. | Open |
| R-05 | Repository intelligence | Repository context selection fails on large, unfamiliar, or complex codebases. | High | High | Critical | Build repository fixtures, measure context relevance, limit context safely, and improve retrieval using evaluation evidence. P04, P13. | Open |
| R-06 | Availability / cost | Model-provider outages, rate limits, latency, or pricing disrupt tasks or exceed budget. | High | High | Critical | Define provider boundaries, timeouts, bounded retries, usage budgets, mock providers, and cost tracking; verify current provider terms before use. P03, P08, P13-P15. | Open |
| R-07 | Reliability | Background jobs are lost, duplicated, or left in inconsistent states during failures or restarts. | Medium | High | High | Keep PostgreSQL as durable source of truth; implement idempotent workers, retry policy, recovery, and failure-injection tests. P07-P08, P14. | Open |
| R-08 | Integration security | GitHub integration creates unauthorized or duplicate pull requests, or acts on the wrong repository/branch. | Medium | Critical | Critical | Apply least-privilege GitHub App permissions, verify webhook signatures, validate approval server-side, isolate branches, and make operations idempotent. P09, P14. | Open |
| R-09 | Data security | Credentials, secrets, or private repository data leak through prompts, logs, artifacts, or generated patches. | Medium | Critical | Critical | Minimize secret exposure, scope credentials, redact logs, control artifact access, and test secret-handling paths. P04-P09, P14. | Open |
| R-10 | Application security | Authentication or authorization flaws expose projects, repositories, tasks, or approvals across users/organizations. | Medium | High | High | Enforce backend RBAC and ownership checks; test cross-project access and approval authorization. P07, P14. | Open |
| R-11 | Architecture / AI | Multi-agent coordination adds complexity, loops, and failure modes before the basic workflow is reliable. | Medium | High | High | Complete the single-Developer end-to-end workflow first; introduce orchestration incrementally with typed state, bounded loops, and checkpoints. P05, P11-P12. | Open |
| R-12 | Infrastructure | Local hardware, deployment limits, or infrastructure costs cannot support the chosen architecture. | Medium | High | High | Validate resource requirements early, keep local development lightweight, use mocks where possible, and assess deployment constraints before committing to providers. P02, P06, P15. | Open |
| R-13 | Evaluation | Weak benchmark coverage or inconsistent test conditions produce misleading AI-quality claims. | Medium | High | High | Use versioned repository fixtures, repeatable prompts and acceptance checks, and record model/runtime/configuration/cost for each run. P03, P13. | Open |
| R-14 | Supply chain / execution | Dependency installation or package lifecycle scripts compromise the worker or execution environment. | Medium | High | High | Run installs and scripts only inside restricted disposable environments; constrain network, filesystem, permissions, and resources. P06, P14. | Open |
| R-15 | Architecture / rework | Unrecorded design changes or premature complexity cause avoidable rework. | Medium | Medium | Medium | Maintain stable ADR identifiers, document trade-offs, validate interfaces early, and prefer the approved modular architecture until evidence supports change. P01-P10. | Open |

## Highest-attention risks

1. **R-01 — Scope growth:** The 498-hour estimate is a planning estimate, not a guarantee. New features must be evaluated against the approved MVP before inclusion.
2. **R-04 — Unsafe execution:** Orchestrix runs repository code and dependencies it does not fully trust. Application-host execution is prohibited. Docker alone is not proof of hostile-code isolation. Public arbitrary-code execution must remain disabled unless isolation is adequately assessed and affordable.
3. **R-02 / R-03 — AI output quality and prompt injection:** A successful model response is not proof of correctness or safety. Changes require validation, testing, review evidence, and human approval.

## Risk management rules

- Revisit each risk when entering its responsible phase and whenever a relevant design or provider changes.
- Add newly discovered risks during implementation; do not force new issues into an unrelated existing entry.
- Record concrete mitigation evidence and test outcomes before changing a risk to mitigated or closed.
- Reassess likelihood, impact, and residual risk before deployment (P14-P15).
- Keep detailed attack scenarios and security controls in `THREAT_MODEL.md`; use this register for cross-project prioritization and phase ownership.
- Do not treat a proposed mitigation, generated configuration, or unexecuted test as proof that a risk has been resolved.

## Current status

All 15 entries are initial open risks. Ratings are qualitative estimates approved for planning, not measured incident probabilities. No mitigation is claimed as implemented or validated solely by this register.
