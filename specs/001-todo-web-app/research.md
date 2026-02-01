# Research: Todo Web Application Implementation

## Overview
This document captures research findings for the Todo Web Application implementation, addressing unknowns and making technology decisions based on the feature specification and constitution.

## Decision: Next.js 16+ Configuration
**Rationale**: Next.js 16+ with App Router is required by the constitution. Need to configure the project structure to support JWT authentication and API routes that connect to the FastAPI backend.

**Alternatives considered**: 
- Pages Router (rejected - App Router is mandated)
- Other frameworks (rejected - Next.js is mandated)

## Decision: FastAPI Project Structure
**Rationale**: FastAPI with Python 3.11 is required by the constitution. Need to structure the backend to handle JWT authentication, user-scoped data access, and RESTful API endpoints.

**Alternatives considered**: 
- Other Python frameworks (rejected - FastAPI is mandated)
- Node.js/Express (rejected - FastAPI is mandated)

## Decision: SQLModel Schema Design
**Rationale**: SQLModel is required by the constitution for database modeling. Will design User and TodoTask models that enforce user isolation and proper relationships.

**Alternatives considered**: 
- SQLAlchemy ORM (rejected - SQLModel is mandated)
- Other ORMs (rejected - SQLModel is mandated)

## Decision: Neon Serverless PostgreSQL Connection
**Rationale**: Neon Serverless PostgreSQL is required by the constitution. Need to implement connection pooling and security best practices.

**Alternatives considered**: 
- Other PostgreSQL providers (rejected - Neon is mandated)
- Other databases (rejected - PostgreSQL is mandated)

## Decision: Better Auth with JWT Implementation
**Rationale**: Better Auth with JWT tokens is required by the constitution. Need to configure JWT issuance, validation, and shared secret management.

**Alternatives considered**: 
- Other auth providers (rejected - Better Auth is mandated)
- Session-based auth (rejected - JWT is mandated)

## Decision: API Communication Pattern
**Rationale**: Need to establish how the Next.js frontend will communicate with the FastAPI backend using JWT tokens for authentication and user scoping.

**Alternatives considered**: 
- Direct database access from frontend (rejected - violates security principles)
- GraphQL (not specified, REST is standard)

## Decision: Environment Configuration Management
**Rationale**: Need to properly manage environment variables for secrets (BETTER_AUTH_SECRET) and service connections as required by the constitution.

**Alternatives considered**: 
- Hardcoded secrets (rejected - violates security principles)
- Insecure storage (rejected - violates security principles)