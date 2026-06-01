from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

from asset_validation.domain import AssetClassification, AssetStatus, AssetType, JobStatus


class AssetCreate(BaseModel):
    value: str = Field(min_length=1, max_length=512)
    asset_type: AssetType
    business_unit: str | None = None
    environment: str | None = None
    criticality: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class AssetRead(BaseModel):
    id: str
    value: str
    asset_type: str
    status: str
    classification: str | None
    confidence_score: float
    business_unit: str | None
    environment: str | None
    criticality: str | None


class AssetSearchResponse(BaseModel):
    items: list[AssetRead]
    total: int


class ClassificationRequest(BaseModel):
    classification: AssetClassification
    confidence_score: float = Field(ge=0, le=1)
    tags: list[str] = Field(default_factory=list)


class JobRequest(BaseModel):
    asset_id: str | None = None
    target: str
    requested_by: str
    approved: bool = False
    approval_reference: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class JobResponse(BaseModel):
    job_id: str
    status: JobStatus
    queue: str | None = None
    safety_decision: str


class TimelineEventRead(BaseModel):
    id: str
    event_type: str
    summary: str
    occurred_at: datetime
    evidence: dict[str, Any]


class TechnologyRead(BaseModel):
    id: str
    asset_id: str
    name: str
    category: str | None
    version: str | None
    confidence_score: float
    evidence: dict[str, Any]

