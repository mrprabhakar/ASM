from asm_common.queue import AssessmentJobMessage, JobKind
from security_workers.catalog import WORKER_PROFILES
from security_workers.runner import WorkerRunner


def test_worker_rejects_unapproved_active_job() -> None:
    runner = WorkerRunner(WORKER_PROFILES["security-assessment"], ["example.com"], 0)
    result = runner.process(
        AssessmentJobMessage(
            kind=JobKind.SECURITY_ASSESSMENT,
            target="example.com",
            requested_by="tester",
        )
    )

    assert result["status"] == "rejected"
    assert result["reason"] == "approval_required"


def test_worker_accepts_approved_allowlisted_job() -> None:
    runner = WorkerRunner(WORKER_PROFILES["validation"], ["*.example.com"], 0)
    result = runner.process(
        AssessmentJobMessage(
            kind=JobKind.VALIDATION,
            target="app.example.com",
            requested_by="tester",
            approved=True,
            approval_reference="APPROVAL-1",
        )
    )

    assert result["status"] == "completed"
    assert result["confidence_score"] == 0.0

