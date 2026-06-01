from datetime import UTC, datetime
from typing import Any

from asm_common.audit import AuditAction, AuditEvent, emit_audit_event
from asm_common.queue import AssessmentJobMessage
from asm_common.safety import InMemoryRateLimiter, evaluate_execution_safety
from security_workers.catalog import WorkerProfile


class WorkerRunner:
    def __init__(
        self,
        profile: WorkerProfile,
        allowlist: list[str],
        rate_limit_seconds: int,
    ) -> None:
        self.profile = profile
        self.allowlist = allowlist
        self.rate_limit_seconds = rate_limit_seconds
        self.rate_limiter = InMemoryRateLimiter()

    def process(self, message: AssessmentJobMessage) -> dict[str, Any]:
        safety = evaluate_execution_safety(
            message.target,
            self.allowlist,
            message.approved,
            message.approval_reference,
        )
        rate_limit = self.rate_limiter.allow(message.target, self.rate_limit_seconds)
        if not safety.allowed or not rate_limit.allowed:
            reason = safety.reason if not safety.allowed else rate_limit.reason
            emit_audit_event(
                AuditEvent(
                    action=AuditAction.ACCESS_CHECK,
                    actor=message.requested_by,
                    resource=message.target,
                    outcome="rejected",
                    metadata={"reason": reason, "worker": self.profile.kind.value},
                )
            )
            return {"status": "rejected", "reason": reason}

        result = {
            "status": "completed",
            "job_id": message.job_id,
            "kind": self.profile.kind.value,
            "target": message.target,
            "validated_at": datetime.now(UTC).isoformat(),
            "tools_declared": list(self.profile.tools),
            "evidence": {
                "mode": "framework",
                "note": "Tool execution adapter placeholder; no active scanner invoked by foundation code.",
            },
            "confidence_score": 0.0,
            "reproducibility": {
                "approval_reference": message.approval_reference,
                "worker": self.profile.kind.value,
            },
        }
        emit_audit_event(
            AuditEvent(
                action=AuditAction.SYSTEM_EVENT,
                actor="security-worker",
                resource=message.target,
                metadata={"job_id": message.job_id, "worker": self.profile.kind.value},
            )
        )
        return result

