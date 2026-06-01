from enum import StrEnum


class AssetType(StrEnum):
    DOMAIN = "domain"
    SUBDOMAIN = "subdomain"
    IP_ADDRESS = "ip_address"
    URL = "url"
    CLOUD_RESOURCE = "cloud_resource"


class AssetStatus(StrEnum):
    DISCOVERED = "discovered"
    VALIDATING = "validating"
    VALIDATED = "validated"
    INACTIVE = "inactive"


class AssetClassification(StrEnum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    PARKED = "PARKED"
    HIGH_VALUE = "HIGH_VALUE"
    TAKEOVER_CANDIDATE = "TAKEOVER_CANDIDATE"
    SHADOW_IT = "SHADOW_IT"
    THIRD_PARTY = "THIRD_PARTY"
    BUSINESS_CRITICAL = "BUSINESS_CRITICAL"


class JobStatus(StrEnum):
    REQUESTED = "requested"
    APPROVED = "approved"
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    REJECTED = "rejected"
    FAILED = "failed"


class FindingSeverity(StrEnum):
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

