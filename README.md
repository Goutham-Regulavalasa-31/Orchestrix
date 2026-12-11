# Orchestrix

Orchestrix is an AI-powered multi-agent software engineering
platform designed to transform development requirements into
controlled, reviewable software changes.

## Project Architecture

- `apps/web` - Next.js frontend
- `apps/api` - Node.js and Express application API
- `apps/ai-engine` - Python and FastAPI AI engine
- `packages/contracts` - Shared contracts
- `infrastructure` - Infrastructure configuration
- `docs` - Architecture and project documentation
- `tests` - Project-level automated tests

## Technology Stack

- Frontend: Next.js, React, Tailwind CSS
- Backend: Node.js, Express
- AI Engine: Python, FastAPI, LangGraph
- Database: PostgreSQL
- Job Coordination: Redis Streams
- Execution: Controlled sandbox
- Integration: GitHub App

## Documentation

- [Development Instructions](DEVELOPMENT.md)
- [Project Context](PROJECT_CONTEXT.md)
- [Roadmap](ROADMAP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Architecture Decisions](docs/DECISIONS.md)

## Project Status

P01 - Product Scope and Architecture: Complete.

P02 - Monorepo and Local Environment: In Progress.

No application implementation is claimed at this stage.
