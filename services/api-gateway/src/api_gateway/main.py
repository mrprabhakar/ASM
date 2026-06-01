from fastapi import APIRouter, Depends, status
from pydantic import BaseModel

from asm_common.api import create_service_app
from asm_common.audit import AuditAction, AuditEvent, emit_audit_event
from asm_common.auth import Principal, Role, require_roles
from asm_common.cache import redis_healthcheck
from asm_common.config import get_settings
from asm_common.database import database_healthcheck
from asm_common.graph import neo4j_healthcheck
from asm_common.health import HealthReport, build_health_report

settings = get_settings()
settings.service_name = "api-gateway"

app = create_service_app(
    settings=settings,
    title="ASM Intelligence Platform API Gateway",
    version="0.1.0",
)

router = APIRouter(prefix="/v1")


class ServiceInfo(BaseModel):
    name: str
    version: str
    environment: str


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    status: str
    message: str


@router.get("/info", tags=["platform"], response_model=ServiceInfo)
def service_info() -> ServiceInfo:
    return ServiceInfo(name="api-gateway", version="0.1.0", environment=settings.environment)


@router.get("/health", tags=["health"], response_model=HealthReport)
def health() -> HealthReport:
    return build_health_report(
        service="api-gateway",
        checks={
            "postgres": database_healthcheck,
            "redis": redis_healthcheck,
            "neo4j": neo4j_healthcheck,
        },
    )


@router.get("/health/live", tags=["health"])
def live() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/ready", tags=["health"], response_model=HealthReport)
def ready() -> HealthReport:
    return health()


@router.post(
    "/auth/login",
    tags=["auth"],
    status_code=status.HTTP_202_ACCEPTED,
    response_model=LoginResponse,
)
def login(request: LoginRequest) -> LoginResponse:
    emit_audit_event(
        AuditEvent(
            action=AuditAction.LOGIN_ATTEMPT,
            actor=request.username,
            outcome="accepted",
            metadata={"provider": "placeholder"},
        )
    )
    return LoginResponse(
        status="accepted",
        message="Authentication provider integration is not implemented in the platform foundation.",
    )


@router.get("/admin/rbac-check", tags=["admin"])
def rbac_check(
    principal: Principal = Depends(require_roles(Role.ADMIN)),
) -> dict[str, str | list[str]]:
    emit_audit_event(
        AuditEvent(
            action=AuditAction.ACCESS_CHECK,
            actor=principal.subject,
            resource="admin/rbac-check",
        )
    )
    return {"subject": principal.subject, "roles": sorted(principal.roles)}


app.include_router(router)

