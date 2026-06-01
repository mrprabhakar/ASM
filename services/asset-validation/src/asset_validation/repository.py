from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from asset_validation.domain import AssetStatus
from asset_validation.models import Asset, AssetTag, AssetTimeline, Technology
from asset_validation.schemas import AssetCreate


def create_asset(db: Session, request: AssetCreate) -> Asset:
    asset = Asset(
        value=request.value,
        asset_type=request.asset_type.value,
        status=AssetStatus.DISCOVERED.value,
        business_unit=request.business_unit,
        environment=request.environment,
        criticality=request.criticality,
        metadata_json=request.metadata,
    )
    db.add(asset)
    db.flush()
    add_timeline_event(db, asset.id, "asset_discovered", f"Asset discovered: {asset.value}", {})
    return asset


def search_assets(db: Session, query: str | None, limit: int, offset: int) -> tuple[list[Asset], int]:
    statement: Select[tuple[Asset]] = select(Asset).order_by(Asset.last_seen_at.desc())
    count_statement = select(func.count()).select_from(Asset)
    if query:
        like = f"%{query}%"
        statement = statement.where(Asset.value.ilike(like))
        count_statement = count_statement.where(Asset.value.ilike(like))
    total = db.scalar(count_statement) or 0
    return list(db.scalars(statement.limit(limit).offset(offset)).all()), total


def add_timeline_event(db: Session, asset_id: str, event_type: str, summary: str, evidence: dict) -> None:
    db.add(
        AssetTimeline(
            asset_id=asset_id,
            event_type=event_type,
            summary=summary,
            evidence_json=evidence,
        )
    )


def classify_asset(
    db: Session,
    asset_id: str,
    classification: str,
    confidence_score: float,
    tags: list[str],
) -> Asset | None:
    asset = db.get(Asset, asset_id)
    if asset is None:
        return None
    asset.classification = classification
    asset.confidence_score = confidence_score
    for tag in tags:
        db.add(AssetTag(asset_id=asset.id, tag=tag, source="classification"))
    add_timeline_event(
        db,
        asset.id,
        "classification_changed",
        f"Asset classified as {classification}",
        {"confidence_score": confidence_score, "tags": tags},
    )
    return asset


def list_timeline(db: Session, asset_id: str) -> list[AssetTimeline]:
    statement = (
        select(AssetTimeline)
        .where(AssetTimeline.asset_id == asset_id)
        .order_by(AssetTimeline.occurred_at.desc())
    )
    return list(db.scalars(statement).all())


def list_technologies(db: Session, asset_id: str | None) -> list[Technology]:
    statement = select(Technology).order_by(Technology.observed_at.desc())
    if asset_id:
        statement = statement.where(Technology.asset_id == asset_id)
    return list(db.scalars(statement).all())

