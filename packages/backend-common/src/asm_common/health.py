from collections.abc import Callable
from enum import StrEnum

from pydantic import BaseModel


class HealthState(StrEnum):
    OK = "ok"
    DEGRADED = "degraded"
    DOWN = "down"


class DependencyHealth(BaseModel):
    name: str
    status: HealthState
    details: str | None = None


class HealthReport(BaseModel):
    service: str
    status: HealthState
    dependencies: list[DependencyHealth]


def check_dependency(name: str, check: Callable[[], bool]) -> DependencyHealth:
    try:
        is_healthy = check()
    except Exception as exc:
        return DependencyHealth(name=name, status=HealthState.DOWN, details=str(exc))
    return DependencyHealth(name=name, status=HealthState.OK if is_healthy else HealthState.DOWN)


def build_health_report(service: str, checks: dict[str, Callable[[], bool]]) -> HealthReport:
    dependencies = [check_dependency(name, check) for name, check in checks.items()]
    status = HealthState.OK
    if any(dependency.status == HealthState.DOWN for dependency in dependencies):
        status = HealthState.DEGRADED
    return HealthReport(service=service, status=status, dependencies=dependencies)

