# Job Application Tracker

A production-style Job Application Tracker built with FastAPI, MySQL, SQLAlchemy, Alembic, JWT authentication, Docker, GitHub Actions, pytest, and an optional React + Vite frontend.

The project is intentionally clean and interview-friendly: each layer has a clear responsibility, the schema is normalized, and the APIs are small enough for a fresher software engineer to explain confidently.

## Features

- User signup and login with bcrypt password hashing
- JWT access tokens and protected routes
- CRUD APIs for job applications
- Search, filtering, pagination, and sorting
- Analytics API for totals, interviews, rejections, offers, and monthly stats
- MySQL schema with foreign keys, timestamps, and indexes
- FastAPI validation, Swagger docs, CORS, rate limiting, logging, and health checks
- Alembic migrations
- Docker and Docker Compose
- GitHub Actions CI
- Unit and integration tests with pytest
- Optional modern React dashboard with Tailwind, Axios, React Query, and charts

## Tech Stack

Backend: Python 3.11, FastAPI, SQLAlchemy 2, Alembic, MySQL, PyMySQL, Pydantic, python-jose, passlib.

Frontend: React, Vite, Tailwind CSS, Axios, TanStack Query, Recharts, Lucide icons.

DevOps: Docker, Docker Compose, GitHub Actions.

## Project Structure

```text
app/
  api/routes/        HTTP endpoints
  core/              configuration, logging, security
  db/                SQLAlchemy engine/session/base
  middleware/        rate limiting
  models/            SQLAlchemy tables
  repositories/      database query layer
  schemas/           Pydantic request/response models
  services/          business logic
alembic/             database migrations
tests/               pytest API tests
frontend/            optional React UI
.github/workflows/   CI pipeline
```

## Backend Setup

1. Create `.env`:

```bash
cp .env.example .env
```

2. Start MySQL and API:

```bash
docker compose up --build
```

3. Open API docs:

```text
http://localhost:8001/docs
```

4. Health check:

```text
GET http://localhost:8001/health
```

## Local Python Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
alembic upgrade head
uvicorn app.main:app --reload
```

For Linux/macOS activation, use `source .venv/bin/activate`.

## Frontend Setup

```bash
cd frontend
npm ci
npm run dev
```

The UI expects the API at `http://localhost:8000/api/v1` by default. When using this
Docker Compose file, the API is exposed on host port `8001`, so run:

```bash
VITE_API_URL=http://localhost:8001/api/v1 npm run dev
```

## API Overview

Authentication:

- `POST /api/v1/auth/signup`
- `POST /api/v1/auth/login`

Applications:

- `POST /api/v1/applications`
- `GET /api/v1/applications`
- `GET /api/v1/applications/{application_id}`
- `PATCH /api/v1/applications/{application_id}`
- `DELETE /api/v1/applications/{application_id}`

Analytics:

- `GET /api/v1/analytics/summary`

Health:

- `GET /health`

## Example Requests

Signup:

```json
{
  "email": "alex@example.com",
  "full_name": "Alex Ray",
  "password": "StrongPass123"
}
```

Create application:

```json
{
  "company_name": "OpenAI",
  "role": "Backend Engineer",
  "job_link": "https://example.com/jobs/backend",
  "location": "Remote",
  "salary": "120000.00",
  "status": "applied",
  "notes": "Referral submitted",
  "applied_date": "2026-05-01",
  "follow_up_date": "2026-05-10"
}
```

List with filtering:

```text
GET /api/v1/applications?search=engineer&status=interview&page=1&size=10&sort_by=company_name&sort_order=asc
```

## Architecture Explanation

The application uses a simple clean architecture:

- Routes only handle HTTP concerns such as request parsing, dependencies, and response models.
- Services contain business rules such as login validation, ownership checks, and analytics assembly.
- Repositories contain SQLAlchemy queries and hide database details from services.
- Models define database tables and relationships.
- Schemas define API contracts and validation.

This separation makes the code easier to test and explain. For example, changing a query usually affects only a repository, while changing API validation usually affects only a schema.

## Database Design

The schema is normalized:

- `users` stores account data.
- `job_applications` stores applications and references `users.id` through a foreign key.
- One user can own many applications.
- Deleting a user cascades to their applications.

Important indexes:

- `users.email` for login lookup.
- `(user_id, status)` for status filters and analytics counts.
- `(user_id, company_name)` for company search/sort.
- `(user_id, role)` for role search/sort.
- `(user_id, applied_date)` for date sorting and monthly stats.
- `(user_id, follow_up_date)` for follow-up workflows.

These indexes match the most common query patterns. The `user_id` prefix is important because every application query is scoped to the logged-in user.

## Authentication Design

Passwords are never stored directly. The API hashes them using bcrypt through Passlib. Login verifies the submitted password against the stored hash. On success, the API returns a signed JWT with the user ID in the `sub` claim. Protected routes decode the token, load the user, and reject invalid or expired tokens.

## Error Handling and Security

- Pydantic validates request payloads before route logic runs.
- Duplicate emails return `409 Conflict`.
- Invalid credentials return `401 Unauthorized`.
- Missing applications return `404 Not Found`.
- A global exception handler logs unexpected errors and returns a safe generic message.
- CORS allows the configured frontend origins.
- Rate limiting prevents simple request floods.

## Testing

Run:

```bash
pytest
```

The tests use FastAPI `TestClient` and an isolated SQLite database for speed. They cover:

- Signup and login
- Duplicate signup rejection
- Protected route behavior
- Application create, update, delete
- Search, status filtering, pagination, sorting
- Analytics counts and monthly statistics

## Deployment Guide

For a simple VM deployment:

1. Provision a server with Docker and Docker Compose.
2. Set production values in `.env`.
3. Use a strong `JWT_SECRET_KEY`.
4. Use managed MySQL or the Compose MySQL service with persistent volumes.
5. Run `docker compose up --build -d`.
6. Put Nginx or a cloud load balancer in front of the API.
7. Enable HTTPS.
8. Restrict database access to the API network.

For CI/CD, extend `.github/workflows/ci.yml` with a deploy job after tests pass.

## Interview Talking Points

- I used clean architecture so API, business logic, and database logic stay separate.
- I used JWT because it is stateless and works well for REST APIs.
- I hashed passwords with bcrypt because plain-text passwords are unsafe.
- I used Alembic so schema changes are versioned and repeatable.
- I added composite indexes beginning with `user_id` because every application query is scoped to one user.
- I used pagination so large application lists do not load all rows at once.
- I used services and repositories to make testing and future changes easier.
- I used Docker so the app runs the same way locally and in deployment.
