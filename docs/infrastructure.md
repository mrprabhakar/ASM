# Infrastructure

## Runtime Topology

The platform runs with Docker Compose and uses an external PostgreSQL server.

Compose services:

- `nginx`: public ingress, routes `/api/*` to the API gateway and all other traffic to the web app.
- `web`: Next.js administration shell.
- `api-gateway`: FastAPI gateway exposing platform APIs, health, auth placeholders, OpenAPI, and RBAC checks.
- `asset-validation`: FastAPI service for trusted asset inventory, classification, validation job submission, OSINT enrichment requests, and security assessment orchestration.
- `*-worker`: dedicated Redis queue workers for discovery, validation, OSINT, security assessment, technology fingerprinting, and cloud exposure checks.
- `redis`: cache and queue substrate.
- `neo4j`: graph database container.

PostgreSQL is intentionally not declared in Compose. Set `DATABASE_URL` to the managed or externally hosted PostgreSQL instance.

## Ports

| Service | Port | Purpose |
| --- | ---: | --- |
| Nginx | 80 | Public entrypoint |
| Web | 3000 | Direct Next.js access |
| API Gateway | 8000 | Direct API access |
| Asset Validation | 8010 | Direct asset validation API access |
| Redis | 6379 | Cache and queue |
| Neo4j Browser | 7474 | Graph console |
| Neo4j Bolt | 7687 | Graph driver |

## Environment

Use `.env.example` as the source of truth for local configuration. Secrets must not be committed.

Required production values:

- `DATABASE_URL`
- `POSTGRES_HOST`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `JWT_SECRET`
- `NEO4J_PASSWORD`

OIDC variables are present but optional until the identity provider is connected.

## Migrations

Each backend service owns migrations under its service directory. The API gateway includes the initial Alembic framework at `services/api-gateway/migrations`.

Run migrations from the service container or local virtual environment:

```bash
alembic -c services/api-gateway/alembic.ini upgrade head
alembic -c services/asset-validation/alembic.ini upgrade head
```
