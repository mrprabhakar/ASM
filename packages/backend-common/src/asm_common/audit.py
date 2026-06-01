from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field
import structlog

logger = structlog.get_logger("audit")


class AuditAction(StrEnum):
    LOGIN_ATTEMPT = "login_attempt"
    ACCESS_CHECK = "access_check"
    SYSTEM_EVENT = "system_event"


class AuditEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid4()))
    occurred_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    action: AuditAction
    actor: str | None = None
    resource: str | None = None
    outcome: str = "success"
    metadata: dict[str, Any] = Field(default_factory=dict)


def emit_audit_event(event: AuditEvent) -> None:
    logger.info("audit_event", **event.model_dump(mode="json"))

