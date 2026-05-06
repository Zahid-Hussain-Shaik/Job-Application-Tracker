# Job Application Tracker Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a production-style job application tracker suitable for a fresher backend engineering portfolio.

**Architecture:** Use FastAPI routes as the HTTP edge, services for business logic, repositories for SQLAlchemy queries, Pydantic schemas for validation, and Alembic for schema migrations.

**Tech Stack:** Python, FastAPI, SQLAlchemy, Alembic, MySQL, JWT, Docker, GitHub Actions, pytest, React, Vite, Tailwind CSS.

---

### Task 1: Backend Foundation

- [x] Create project folders for routes, core, db, models, schemas, repositories, services, middleware, tests, migrations, CI, and frontend.
- [x] Add Python dependencies and environment example.
- [x] Add FastAPI application factory with CORS, logging, exception handling, rate limiting, docs, and health route.

### Task 2: Authentication

- [x] Add `User` model and auth schemas.
- [x] Add bcrypt password hashing and JWT helpers.
- [x] Add signup and login services/routes.
- [x] Add protected route dependency.
- [x] Add tests for signup, login, duplicates, and missing token.

### Task 3: Applications

- [x] Add application status enum and `JobApplication` model.
- [x] Add repository methods for create, read, update, delete, list, counts, and monthly stats.
- [x] Add service methods for ownership-safe CRUD.
- [x] Add API routes with filtering, search, pagination, and sorting.
- [x] Add tests for CRUD and list behavior.

### Task 4: Analytics

- [x] Add analytics schemas, service, repository count methods, and summary route.
- [x] Add tests for status counts and monthly grouping.

### Task 5: Tooling and Docs

- [x] Add Alembic migration.
- [x] Add Dockerfile and Docker Compose.
- [x] Add GitHub Actions CI.
- [x] Add optional React dashboard.
- [x] Add README with setup, API docs, architecture, deployment, and interview notes.

