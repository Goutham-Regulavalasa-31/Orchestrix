# Orchestrix Development Guide

## 1. Project Structure

Orchestrix uses a monorepo architecture.

### Applications
- `apps/web`: Next.js frontend
- `apps/api`: Express application API
- `apps/ai-engine`: Python/FastAPI AI engine

### Shared Packages
- `packages/contracts`: Shared application contracts

### Supporting Directories
- `infrastructure`: Infrastructure configuration
- `docs`: Project documentation
- `tests`: Project-level automated tests

## 2. Prerequisites

- Git
- Node.js and npm
- Python 3
- Docker Desktop
- Docker Compose

Verify installations:

```bash
git --version
node --version
npm --version
python --version
docker --version
docker compose version
```

## 3. Development Principles

1. Follow the approved architecture and roadmap.
2. Keep application responsibilities separated.
3. Reuse shared contracts where appropriate.
4. Never commit secrets or environment files.
5. Use Python virtual environments.
6. Keep dependencies isolated.
7. Write tests for implemented functionality.
8. Document significant architectural decisions.
9. Never execute untrusted repository code directly on the application host.
10. Require explicit human approval before GitHub PR creation.

## 4. Git Workflow

Check repository status:

```bash
git status
```

Create a feature branch:

```bash
git switch -c feature/your-feature
```

Stage selected files:

```bash
git add <files>
```

Commit:

```bash
git commit -m "type: descriptive message"
```

## 5. Environment Variables

- Keep actual secrets in local environment files.
- Never commit `.env` files.
- Maintain safe `.env.example` files.
- Never put real API keys or passwords in examples.

## 6. Application Setup

Application-specific installation and execution instructions will be added when each application is initialized.

## 7. Documentation

Update relevant documentation when implementing significant features, changing architecture, or resolving known issues.

Refer to ROADMAP.md and PROGRESS.md for current project status.
