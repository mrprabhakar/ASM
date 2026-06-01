# ASM Intelligence Platform

API-first microservices foundation for the ASM Intelligence Platform.

This repository intentionally contains platform scaffolding only: application shell, service framework, infrastructure wiring, standards, and health/audit/RBAC foundations. Business-domain services should be added as separate backend services under `services/`.

## Architecture

- Frontend: Next.js 15, React 19, TypeScript, TailwindCSS, ShadCN-ready component layout
- Backend: FastAPI on Python 3.12
- ORM and migrations: SQLAlchemy 2.x and Alembic
- Cache and queue substrate: Redis
- Graph storage: Neo4j
- Auth: JWT validation with OIDC-ready configuration
- Reverse proxy: Nginx
- Runtime: Docker Compose
- Database: external PostgreSQL server only; no local PostgreSQL container is defined

## Quick Start

1. Copy `.env.example` to `.env`.
2. Fill the external PostgreSQL settings.
3. Start the platform:

```powershell
docker compose up --build
```

Services:

- Frontend: `http://localhost:3000`
- API Gateway: `http://localhost:8000`
- Asset Validation API: `http://localhost:8010`
- Reverse proxy: `http://localhost`
- OpenAPI: `http://localhost:8000/docs`
- Asset Validation OpenAPI: `http://localhost/api/assets/docs`
- Neo4j browser: `http://localhost:7474`

## Repository Layout

```text
apps/
  web/                  Next.js shell application
services/
  api-gateway/          FastAPI API gateway
  asset-validation/     Asset inventory, validation, assessment job APIs
  security-workers/     Dedicated Redis queue security worker framework
packages/
  backend-common/       Shared FastAPI, config, DB, auth, audit, health framework
infra/
  nginx/                Reverse proxy configuration
docs/                   Architecture and engineering standards
.github/workflows/     CI pipeline definitions
```

## Sprint 2 Security Layer

The security assessment layer adds six dedicated worker containers:

- `discovery-worker`
- `validation-worker`
- `osint-worker`
- `security-assessment-worker`
- `technology-fingerprinting-worker`
- `cloud-exposure-worker`

Active assessment jobs require `ASSESSMENT_ALLOWLIST`, explicit approval, an approval reference, rate limiting, and audit logging before worker execution. Scanner adapters are intentionally isolated to worker containers and are placeholders in the foundation.
