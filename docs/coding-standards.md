# Coding Standards

## Python

- Python version: 3.12.
- Use type hints for public functions.
- Use SQLAlchemy 2.x declarative models and Alembic migrations.
- Keep shared framework code in `packages/backend-common`.
- Keep service-specific code in `services/<service-name>`.
- Use dependency injection for request-scoped resources.
- Use Ruff for linting.

## TypeScript And React

- Use TypeScript strict mode.
- Use App Router patterns for Next.js.
- Keep reusable UI primitives under `src/components/ui`.
- Keep API clients and shared types under `src/lib`.
- Prefer server components for read-only platform views.
- Use Tailwind utility classes consistent with ShadCN conventions.

## Configuration

- Configuration must come from environment variables.
- `.env.example` documents supported variables.
- Secrets must never be committed.
- Local PostgreSQL containers are prohibited; use `DATABASE_URL` for an external PostgreSQL server.

## Service Boundaries

- API Gateway owns cross-cutting platform endpoints.
- Business logic must be implemented in future dedicated services.
- Shared packages may contain framework code, not product-specific workflows.

## Database Changes

- Every schema change requires an Alembic migration.
- Migrations must be reviewed with the owning service code.
- Generated migration files should be edited for clarity before merge.

