"""asset validation schema

Revision ID: 20260531_0001
Revises:
Create Date: 2026-05-31
"""

from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "20260531_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def timestamps() -> list[sa.Column]:
    return [
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    ]


def upgrade() -> None:
    op.create_table(
        "assets",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("value", sa.String(512), nullable=False),
        sa.Column("asset_type", sa.String(64), nullable=False),
        sa.Column("status", sa.String(64), nullable=False),
        sa.Column("classification", sa.String(64), nullable=True),
        sa.Column("confidence_score", sa.Float(), nullable=False),
        sa.Column("business_unit", sa.String(255), nullable=True),
        sa.Column("environment", sa.String(64), nullable=True),
        sa.Column("criticality", sa.String(64), nullable=True),
        sa.Column("first_seen_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_seen_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("metadata_json", sa.JSON(), nullable=False),
        sa.UniqueConstraint("value", name="uq_assets_value"),
    )
    op.create_index("ix_assets_value", "assets", ["value"])

    op.create_table(
        "asset_owners",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("business_unit", sa.String(255), nullable=False),
        sa.Column("application", sa.String(255), nullable=True),
        sa.Column("owner", sa.String(255), nullable=True),
        sa.Column("criticality", sa.String(64), nullable=True),
        sa.Column("environment", sa.String(64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_asset_owners_asset_id", "asset_owners", ["asset_id"])

    op.create_table(
        "asset_tags",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("tag", sa.String(128), nullable=False),
        sa.Column("source", sa.String(128), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_asset_tags_asset_id", "asset_tags", ["asset_id"])
    op.create_index("ix_asset_tags_asset_tag", "asset_tags", ["asset_id", "tag"])

    op.create_table(
        "asset_timelines",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("event_type", sa.String(128), nullable=False),
        sa.Column("summary", sa.String(512), nullable=False),
        sa.Column("occurred_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("evidence_json", sa.JSON(), nullable=False),
    )
    op.create_index("ix_asset_timelines_asset_id", "asset_timelines", ["asset_id"])
    op.create_index("ix_asset_timelines_occurred_at", "asset_timelines", ["occurred_at"])

    op.create_table(
        "dns_records",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("record_type", sa.String(16), nullable=False),
        sa.Column("name", sa.String(512), nullable=False),
        sa.Column("value", sa.Text(), nullable=False),
        sa.Column("ttl", sa.Integer(), nullable=True),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_dns_records_asset_id", "dns_records", ["asset_id"])

    op.create_table(
        "certificates",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("subject", sa.String(512), nullable=True),
        sa.Column("issuer", sa.String(512), nullable=True),
        sa.Column("serial_number", sa.String(255), nullable=True),
        sa.Column("not_before", sa.DateTime(timezone=True), nullable=True),
        sa.Column("not_after", sa.DateTime(timezone=True), nullable=True),
        sa.Column("san_json", sa.JSON(), nullable=False),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_certificates_asset_id", "certificates", ["asset_id"])

    op.create_table(
        "technologies",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("category", sa.String(128), nullable=True),
        sa.Column("version", sa.String(128), nullable=True),
        sa.Column("confidence_score", sa.Float(), nullable=False),
        sa.Column("evidence_json", sa.JSON(), nullable=False),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_technologies_asset_id", "technologies", ["asset_id"])
    op.create_index("ix_technologies_asset_name", "technologies", ["asset_id", "name"])

    op.create_table(
        "osint_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("ownership_json", sa.JSON(), nullable=False),
        sa.Column("asn_json", sa.JSON(), nullable=False),
        sa.Column("geolocation_json", sa.JSON(), nullable=False),
        sa.Column("exposure_timeline_json", sa.JSON(), nullable=False),
        sa.Column("collected_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_osint_profiles_asset_id", "osint_profiles", ["asset_id"])

    op.create_table(
        "validation_runs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("stage", sa.String(128), nullable=False),
        sa.Column("status", sa.String(64), nullable=False),
        sa.Column("confidence_score", sa.Float(), nullable=False),
        sa.Column("evidence_json", sa.JSON(), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_validation_runs_asset_id", "validation_runs", ["asset_id"])

    op.create_table(
        "security_findings",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("title", sa.String(512), nullable=False),
        sa.Column("severity", sa.String(64), nullable=False),
        sa.Column("confidence_score", sa.Float(), nullable=False),
        sa.Column("evidence_json", sa.JSON(), nullable=False),
        sa.Column("reproducibility_json", sa.JSON(), nullable=False),
        sa.Column("validation_timestamp", sa.DateTime(timezone=True), nullable=True),
        sa.Column("source", sa.String(128), nullable=False),
    )
    op.create_index("ix_security_findings_asset_id", "security_findings", ["asset_id"])

    op.create_table(
        "cloud_exposures",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=False),
        sa.Column("provider", sa.String(64), nullable=False),
        sa.Column("resource_name", sa.String(512), nullable=False),
        sa.Column("exposure_type", sa.String(128), nullable=False),
        sa.Column("public_read", sa.Boolean(), nullable=False),
        sa.Column("public_write", sa.Boolean(), nullable=False),
        sa.Column("evidence_json", sa.JSON(), nullable=False),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_cloud_exposures_asset_id", "cloud_exposures", ["asset_id"])

    op.create_table(
        "assessment_jobs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("asset_id", sa.String(36), sa.ForeignKey("assets.id"), nullable=True),
        sa.Column("job_type", sa.String(128), nullable=False),
        sa.Column("target", sa.String(512), nullable=False),
        sa.Column("status", sa.String(64), nullable=False),
        sa.Column("requested_by", sa.String(255), nullable=False),
        sa.Column("approved_by", sa.String(255), nullable=True),
        sa.Column("approval_reference", sa.String(255), nullable=True),
        sa.Column("safety_decision", sa.String(128), nullable=True),
        sa.Column("metadata_json", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )
    op.create_index("ix_assessment_jobs_asset_id", "assessment_jobs", ["asset_id"])


def downgrade() -> None:
    for table in [
        "assessment_jobs",
        "cloud_exposures",
        "security_findings",
        "validation_runs",
        "osint_profiles",
        "technologies",
        "certificates",
        "dns_records",
        "asset_timelines",
        "asset_tags",
        "asset_owners",
        "assets",
    ]:
        op.drop_table(table)

