from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from asm_common.api import create_service_app
from asm_common.audit import AuditAction, AuditEvent, emit_audit_event
from asm_common.cache import redis_healthcheck
from asm_common.config import get_settings
from asm_common.database import database_healthcheck, get_db
from asm_common.health import HealthReport, build_health_report
from asm_common.queue import AssessmentJobMessage, JobKind, QueueName, enqueue_job
from asm_common.safety import evaluate_execution_safety
from asset_validation.domain import JobStatus
from asset_validation.models import AssessmentJob
from asset_validation.repository import (
    classify_asset,
    create_asset,
    list_technologies,
    list_timeline,
    search_assets,
)
from asset_validation.schemas import (
    AssetCreate,
    AssetRead,
    AssetSearchResponse,
    ClassificationRequest,
    JobRequest,
    JobResponse,
    TechnologyRead,
    TimelineEventRead,
)

settings = get_settings()
settings.service_name = "asset-validation"

app = create_service_app(settings, "ASM Asset Validation Service", "0.2.0")
router = APIRouter(prefix="/v1")

ASSESSMENT_ALLOWLIST = [
    item.strip()
    for item in getattr(settings, "assessment_allowlist", "").split(",")
    if item.strip()
]


def to_asset_read(asset) -> AssetRead:
    return AssetRead(
        id=asset.id,
        value=asset.value,
        asset_type=asset.asset_type,
        status=asset.status,
        classification=asset.classification,
        confidence_score=asset.confidence_score,
        business_unit=asset.business_unit,
        environment=asset.environment,
        criticality=asset.criticality,
    )


@router.get("/health", tags=["health"], response_model=HealthReport)
def health() -> HealthReport:
    return build_health_report(
        "asset-validation",
        {"postgres": database_healthcheck, "redis": redis_healthcheck},
    )


@router.get("/health/live", tags=["health"])
def live() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/assets", tags=["assets"], response_model=AssetSearchResponse)
def asset_search(
    q: str | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> AssetSearchResponse:
    assets, total = search_assets(db, q, limit, offset)
    return AssetSearchResponse(items=[to_asset_read(asset) for asset in assets], total=total)


@router.post("/assets", tags=["assets"], status_code=status.HTTP_201_CREATED, response_model=AssetRead)
def register_asset(request: AssetCreate, db: Session = Depends(get_db)) -> AssetRead:
    asset = create_asset(db, request)
    db.commit()
    emit_audit_event(
        AuditEvent(
            action=AuditAction.SYSTEM_EVENT,
            actor="asset-validation",
            resource=asset.value,
            metadata={"event": "asset_registered"},
        )
    )
    return to_asset_read(asset)


@router.post("/assets/{asset_id}/classification", tags=["assets"], response_model=AssetRead)
def asset_classification(
    asset_id: str,
    request: ClassificationRequest,
    db: Session = Depends(get_db),
) -> AssetRead:
    asset = classify_asset(
        db,
        asset_id,
        request.classification.value,
        request.confidence_score,
        request.tags,
    )
    if asset is None:
        raise HTTPException(status_code=404, detail="Asset not found")
    db.commit()
    return to_asset_read(asset)


@router.get("/assets/{asset_id}/timeline", tags=["timeline"], response_model=list[TimelineEventRead])
def asset_timeline(asset_id: str, db: Session = Depends(get_db)) -> list[TimelineEventRead]:
    return [
        TimelineEventRead(
            id=event.id,
            event_type=event.event_type,
            summary=event.summary,
            occurred_at=event.occurred_at,
            evidence=event.evidence_json,
        )
        for event in list_timeline(db, asset_id)
    ]


@router.get("/technologies", tags=["technology"], response_model=list[TechnologyRead])
def technology_inventory(
    asset_id: str | None = None,
    db: Session = Depends(get_db),
) -> list[TechnologyRead]:
    return [
        TechnologyRead(
            id=technology.id,
            asset_id=technology.asset_id,
            name=technology.name,
            category=technology.category,
            version=technology.version,
            confidence_score=technology.confidence_score,
            evidence=technology.evidence_json,
        )
        for technology in list_technologies(db, asset_id)
    ]


def submit_job(
    request: JobRequest,
    kind: JobKind,
    queue_name: QueueName,
    db: Session,
) -> JobResponse:
    decision = evaluate_execution_safety(
        request.target,
        ASSESSMENT_ALLOWLIST,
        request.approved,
        request.approval_reference,
    )
    job = AssessmentJob(
        asset_id=request.asset_id,
        job_type=kind.value,
        target=request.target,
        requested_by=request.requested_by,
        approval_reference=request.approval_reference,
        status=JobStatus.QUEUED.value if decision.allowed else JobStatus.REJECTED.value,
        safety_decision=decision.reason,
        metadata_json=request.metadata,
    )
    db.add(job)
    db.commit()

    if not decision.allowed:
        emit_audit_event(
            AuditEvent(
                action=AuditAction.ACCESS_CHECK,
                actor=request.requested_by,
                resource=request.target,
                outcome="rejected",
                metadata={"reason": decision.reason, "job_type": kind.value},
            )
        )
        return JobResponse(job_id=job.id, status=JobStatus.REJECTED, safety_decision=decision.reason)

    enqueue_job(
        queue_name,
        AssessmentJobMessage(
            job_id=job.id,
            kind=kind,
            asset_id=request.asset_id,
            target=request.target,
            requested_by=request.requested_by,
            approved=request.approved,
            approval_reference=request.approval_reference,
            metadata=request.metadata,
        ),
    )
    return JobResponse(
        job_id=job.id,
        status=JobStatus.QUEUED,
        queue=queue_name.value,
        safety_decision=decision.reason,
    )


@router.post("/assets/validate", tags=["validation"], response_model=JobResponse)
def request_asset_validation(request: JobRequest, db: Session = Depends(get_db)) -> JobResponse:
    return submit_job(request, JobKind.VALIDATION, QueueName.VALIDATION, db)


@router.post("/osint/enrich", tags=["osint"], response_model=JobResponse)
def request_osint_enrichment(request: JobRequest, db: Session = Depends(get_db)) -> JobResponse:
    return submit_job(request, JobKind.OSINT, QueueName.OSINT, db)


@router.post("/security/assess", tags=["security"], response_model=JobResponse)
def request_security_assessment(request: JobRequest, db: Session = Depends(get_db)) -> JobResponse:
    return submit_job(request, JobKind.SECURITY_ASSESSMENT, QueueName.SECURITY_ASSESSMENT, db)


@router.post("/cloud/exposure", tags=["cloud"], response_model=JobResponse)
def request_cloud_exposure(request: JobRequest, db: Session = Depends(get_db)) -> JobResponse:
    return submit_job(request, JobKind.CLOUD_EXPOSURE, QueueName.CLOUD_EXPOSURE, db)


@router.post("/technology/fingerprint", tags=["technology"], response_model=JobResponse)
def request_technology_fingerprint(request: JobRequest, db: Session = Depends(get_db)) -> JobResponse:
    return submit_job(
        request,
        JobKind.TECHNOLOGY_FINGERPRINTING,
        QueueName.TECHNOLOGY_FINGERPRINTING,
        db,
    )


app.include_router(router)

