# Orchestrix â€” Early Frontend Wireframes

Status: Reviewed and approved as an initial planning artifact in P01-S03
Last updated: 6 December 2026

## 1. Purpose and design principles

This document defines the early information architecture, primary screens, and user interactions for the Orchestrix MVP. These are functional wireframes, not final visual designs or production UI specifications.

Design principles:

- Keep the primary workflow visible: connect a repository, submit a task, inspect execution evidence, and approve or reject proposed changes.
- Make task status and the latest trustworthy evidence easy to understand.
- Show actual backend state. Do not fabricate progress percentages, agent activity, test outcomes, or completion states.
- Enforce authorization in the Express API; hiding a control in the frontend is not a security control.
- Make destructive or externally visible actions explicit and confirmable.
- Keep the first release focused; defer advanced analytics and decorative agent visualizations.

## 2. Application navigation

Proposed primary navigation:

1. Dashboard â€” workspace overview, recent projects, tasks requiring attention.
2. Projects â€” create and manage projects.
3. Tasks â€” searchable/listable task history and statuses.
4. Team â€” project/workspace membership and roles, subject to the approved permission model.
5. Settings â€” account, workspace, and GitHub integration settings.

Project-level navigation exposes repository connections and project details. Task-specific navigation exposes execution history, current execution, diffs, tests, reviews, and approval.

## 3. MVP screens and interactions

### 3.1 Authentication

Purpose: allow a user to register, sign in, sign out, and view the current account.

Key elements:
- Registration and login forms.
- Validation and actionable error messages.
- Current-user/account menu after authentication.

Security notes:
- Authentication state is established and validated by the server.
- Do not expose credentials or session secrets in client logs or URLs.
- Exact cookie/token strategy is deferred to API implementation.

### 3.2 Dashboard

Purpose: provide a quick view of the user's authorized workspace activity.

Key elements:
- Workspace/project selector where applicable.
- Summary counts for projects and tasks, derived from API data.
- Recent tasks with status and last-updated time.
- Tasks awaiting approval or requiring attention.
- Primary action to create a task or project.

Empty state: explain how to create a project and connect a repository.

### 3.3 Projects and repository management

Purpose: create projects and connect authorized GitHub repositories.

Key elements:
- Project list and project details.
- Project members and role visibility.
- Connected repository list, provider, owner/name, and connection status.
- Connect repository action using the GitHub App authorization flow.
- Disconnect repository action with confirmation and clear consequences.

Security notes:
- Display only projects and repositories the current user may access.
- Repository installation/authorization must be verified by the backend.
- Never display installation tokens or private credentials.

### 3.4 Team

Purpose: let authorized project/workspace administrators manage membership.

Key elements:
- Member list and assigned role.
- Invite/add member flow.
- Role change and removal actions for authorized users.
- Clear permission feedback when an action is not allowed.

The proposed roles are Project Owner, Administrator, Developer, and Viewer. Exact role-to-action permissions must be finalized in the authorization implementation.

### 3.5 Task creation

Purpose: submit a new feature request or an existing-code improvement.

Key elements:
- Project and authorized repository selector.
- Task title and detailed requirement description.
- Task type: feature development or code improvement.
- Submit action and validation feedback.
- On acceptance, show the returned task ID and queued state.

Interaction:
1. User selects a project and repository.
2. User describes the requested change.
3. Frontend submits to the Express API.
4. API validates identity, authorization, repository association, and input.
5. API returns `202 Accepted` with a task ID when the task is queued.
6. Frontend navigates to the task execution workspace.

### 3.6 Task execution workspace

Purpose: show task state, execution attempts, workflow activity, and available evidence.

Key elements:
- Task title, description, project, repository, and current status.
- Current execution attempt and execution history.
- Current workflow stage and timestamped activity events.
- Agent activity only when the backend reports it; do not imply all agents are implemented in the initial MVP.
- Links to generated changes, test results, logs, and review findings as they become available.
- Cancellation request when the task state and user's permissions allow it.

Interaction:
- Initially use polling against the Express API for task status.
- Show last-updated time and distinguish queued, running, awaiting approval, completed, failed, and cancelled states.
- On failure, show a concise reason and relevant bounded logs; do not expose secrets.
- Cancellation is a request to the backend and may be cooperative/asynchronous, not an instant UI-only state change.

### 3.7 Execution history

Purpose: preserve visibility into retries and previous outcomes.

Key elements:
- Attempt number, status, start/end times, and summary.
- Links to each attempt's test results, review findings, and proposed diff.
- Clear indication of which execution is the current candidate for approval.

### 3.8 Code review and approval

Purpose: let an authorized human inspect the proposed changes and evidence before a pull request is created.

Key elements:
- Review summary and findings with severity and evidence.
- Changed-file list and readable unified/side-by-side diff.
- Test results, including passed, failed, skipped, and unavailable states where applicable.
- Approve and reject actions with optional comment.
- Clear indication that approval creates a pull request; it does not merge it.

Approval interaction:
1. User opens an execution in `AWAITING_APPROVAL`.
2. User inspects the diff, tests, and review findings.
3. User approves or rejects with an optional comment.
4. Express verifies authorization, execution ownership/project access, current state, and idempotency.
5. Only after a valid approval may the GitHub integration create a PR for the approved change.
6. The resulting PR link or failure is persisted and displayed.

No PR creation before explicit approval. No automatic merge.

### 3.9 Settings

Purpose: manage account and workspace preferences and view GitHub integration status.

Key elements:
- Account details and sign-out.
- Workspace/project settings according to role.
- GitHub App connection status and authorized repository access.
- No secret/private key display.

## 4. Primary user journey

1. Register or sign in.
2. Create or select a project.
3. Connect an authorized GitHub repository.
4. Submit a feature-development or code-improvement task.
5. Monitor task execution and inspect progress.
6. Inspect generated changes, test evidence, and review findings.
7. Approve or reject the proposed changes.
8. If approved, view the created GitHub pull request.

## 5. MVP screen priority

Core workflow screens:
- Authentication
- Dashboard
- Projects and repository management
- Task creation
- Task execution workspace
- Code review and approval

Supporting screens:
- Team
- Execution history
- Settings

Advanced analytics, elaborate agent animations, advanced IDE integrations, and detailed visual workflow editors are deferred.

## 6. Open implementation details

The following are intentionally not fixed by these early wireframes:
- Final visual system, responsive breakpoints, and component library details.
- Exact role/permission matrix.
- Authentication cookie/session strategy.
- Exact polling interval and backoff policy.
- Exact task and execution state-transition schema.
- Whether logs/diffs are streamed, paginated, or fetched on demand.
- Accessibility acceptance checks and browser support matrix.

These will be resolved in the relevant implementation phases.
