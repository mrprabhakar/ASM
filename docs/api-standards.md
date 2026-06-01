# API Standards

## Principles

- All service APIs are versioned under `/v1`.
- OpenAPI must be available at `/openapi.json`; Swagger UI must be available at `/docs`.
- Request and response models must use Pydantic models.
- Business services should not expose database internals or ORM models directly.
- All protected endpoints must use shared auth dependencies from `asm_common.auth`.

## Health Endpoints

Every service must expose:

- `/v1/health/live`: process liveness.
- `/v1/health/ready`: dependency readiness.
- `/v1/health`: aggregate service and dependency report.

Health response:

```json
{
  "service": "api-gateway",
  "status": "ok",
  "dependencies": [
    { "name": "postgres", "status": "ok" }
  ]
}
```

## Authentication And Authorization

- JWT bearer auth is the default service contract.
- OIDC discovery settings are reserved for identity provider integration.
- Role checks must use `require_roles`.
- Initial platform roles are `admin`, `analyst`, and `viewer`.

## Audit Logging

Security-relevant and administrative actions must emit `AuditEvent` records through `emit_audit_event`.

## Security Assessment APIs

Assessment request APIs must enforce safety controls before enqueueing work:

- `approved` must be `true`.
- `approval_reference` must be provided.
- `target` must match `ASSESSMENT_ALLOWLIST`.
- Rejections must be stored as assessment jobs and audited.

API containers must not install or execute scanner tooling. Active tooling belongs only in dedicated worker images.

Minimum audit fields:

- `action`
- `actor`
- `resource`
- `outcome`
- `metadata`

## Error Shape

Use FastAPI `HTTPException` for platform errors and structured Pydantic responses for domain errors once business services are introduced.
