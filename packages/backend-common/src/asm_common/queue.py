from datetime import UTC, datetime
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field
from redis.exceptions import TimeoutError as RedisTimeoutError

from asm_common.cache import get_redis


class QueueName(StrEnum):
    DISCOVERY = "queue:discovery"
    VALIDATION = "queue:validation"
    OSINT = "queue:osint"
    SECURITY_ASSESSMENT = "queue:security_assessment"
    TECHNOLOGY_FINGERPRINTING = "queue:technology_fingerprinting"
    CLOUD_EXPOSURE = "queue:cloud_exposure"


class JobKind(StrEnum):
    DISCOVERY = "discovery"
    VALIDATION = "validation"
    OSINT = "osint"
    SECURITY_ASSESSMENT = "security_assessment"
    TECHNOLOGY_FINGERPRINTING = "technology_fingerprinting"
    CLOUD_EXPOSURE = "cloud_exposure"


class AssessmentJobMessage(BaseModel):
    job_id: str = Field(default_factory=lambda: str(uuid4()))
    kind: JobKind
    asset_id: str | None = None
    target: str
    requested_by: str
    approved: bool = False
    approval_reference: str | None = None
    requested_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    metadata: dict[str, Any] = Field(default_factory=dict)


def enqueue_job(queue_name: QueueName, message: AssessmentJobMessage) -> str:
    get_redis().rpush(queue_name.value, message.model_dump_json())
    return message.job_id


def dequeue_job(queue_name: QueueName, timeout_seconds: int = 5) -> AssessmentJobMessage | None:
    try:
        payload = get_redis().blpop(queue_name.value, timeout=timeout_seconds)
    except RedisTimeoutError:
        return None
    if payload is None:
        return None
    _, raw_message = payload
    return AssessmentJobMessage.model_validate_json(raw_message)
