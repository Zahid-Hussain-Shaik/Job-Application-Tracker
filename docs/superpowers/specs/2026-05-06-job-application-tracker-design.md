# Job Application Tracker Design

## Goal

Build a resume-ready job application tracker with a production-style FastAPI backend, MySQL persistence, JWT authentication, tests, Docker, CI, and an optional React dashboard.

## Architecture

The backend follows clean architecture with routes, schemas, services, repositories, models, core configuration, middleware, and tests. Routes expose HTTP behavior, services handle business rules, repositories own SQLAlchemy queries, and models define persistence.

## Data Model

The database has `users` and `job_applications`. Applications belong to users through a foreign key. Searchable and sortable fields use composite indexes with `user_id` first because all application queries are user-scoped.

## API Scope

The API supports signup, login, JWT-protected application CRUD, list search/filter/pagination/sorting, analytics summary, Swagger docs, and health checks.

## Frontend Scope

The optional frontend provides login/signup, stats cards, application form, searchable table, status filtering, and monthly charting.

## Testing

Tests use FastAPI `TestClient` and an isolated SQLite database to cover authentication, protected routes, CRUD, filtering, pagination, sorting, and analytics.

