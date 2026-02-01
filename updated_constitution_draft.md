<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections (new constitution)
Removed sections: N/A
Templates requiring updates: 
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated  
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ✅ reviewed
- README.md ⚠ pending
Follow-up TODOs: None
-->

# Phase II Todo Full-Stack Web Application Constitution

## Core Principles

### Correctness of functionality across frontend and backend
All features must strictly follow the given specification; All functionality must work as defined in the requirements; Backend and frontend must integrate seamlessly

### Security-first authentication and authorization
Authentication must use Better Auth with JWT tokens; All API requests must be authenticated and user-scoped; Backend must verify JWTs independently using shared secret; All endpoints require a valid JWT token; Requests without or with invalid token return 401 Unauthorized; Task ownership must be enforced on every CRUD operation; JWT expiry must be respected; No sensitive data exposed to frontend

### Clear separation of concerns (frontend, backend, auth)
Frontend (Next.js 16+ App Router) handles UI and user interactions; Backend (Python FastAPI) manages business logic and data processing; Authentication (Better Auth) handles user sessions and token management; Each layer must maintain distinct responsibilities

### Reproducibility through spec-driven and prompt-driven workflow
No manual coding; all implementation via qwen using plans and tasks; Code and architecture decisions must be explainable and traceable; Spec → Plan → Tasks → Implementation loop is fully traceable

### Clarity for reviewers with computer science / software engineering background
Code must be well-structured and follow established patterns; Documentation and comments should clarify complex logic; Architecture decisions must be justified and recorded

### Technology stack adherence
Tech stack is fixed: Frontend: Next.js 16+ (App Router), Backend: Python FastAPI, ORM: SQLModel, Database: Neon Serverless PostgreSQL, Authentication: Better Auth + JWT; REST API endpoints must match the defined routes; Each user may only access their own tasks; Environment variables must be used for secrets (BETTER_AUTH_SECRET)

## Additional Constraints

All features must strictly follow the given specification; Authentication must use Better Auth with JWT tokens; All API requests must be authenticated and user-scoped; Backend must verify JWTs independently using shared secret; No manual coding; all implementation via qwen using plans and tasks; Code and architecture decisions must be explainable and traceable

## Development Workflow

Spec → Plan → Tasks → Implementation loop is fully traceable; All implementation must follow Agentic Dev Stack workflow; Code reviews must verify compliance with all principles

## Governance
Constitution supersedes all other practices; Amendments require documentation and approval; All PRs/reviews must verify compliance; Version: 1.0.0; Ratified: 2026-01-09; Last Amended: 2026-01-09

**Version**: 1.0.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-09