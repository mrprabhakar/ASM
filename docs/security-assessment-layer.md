# Security Assessment Layer

## Scope

Sprint 2 adds the Asset Validation Service and dedicated security worker framework. The goal is to convert discovered assets into validated, classified, trusted inventory and queue controlled enrichment or assessment jobs.

No business-specific attack surface logic is embedded in the API gateway.

## Services

- `asset-validation`: FastAPI service for asset inventory, classification, timeline, technology inventory, and job submission APIs.
- `discovery-worker`: passive discovery queue worker for Amass, Subfinder, Assetfinder, CT logs, Whois, and ASN source adapters.
- `validation-worker`: DNS, network, and HTTP validation worker framework.
- `osint-worker`: enrichment worker framework for Whois, SecurityTrails, Shodan, Censys, TheHarvester, GitHub Search, and CT sources.
- `security-assessment-worker`: controlled validation worker framework for Nuclei, TestSSL, Nikto, Nmap NSE, SSLScan, HTTPX, and DNSX adapters.
- `technology-fingerprinting-worker`: framework for WhatWeb, Wappalyzer patterns, and WAFW00F adapters.
- `cloud-exposure-worker`: framework for AWS S3, Azure Blob, and GCP bucket exposure validation adapters.

Security tools must be installed only in worker images, never in API containers.

## Queues

Redis queues:

- `queue:discovery`
- `queue:validation`
- `queue:osint`
- `queue:security_assessment`
- `queue:technology_fingerprinting`
- `queue:cloud_exposure`

Jobs use the shared `AssessmentJobMessage` contract in `asm_common.queue`.

## Safety Controls

Active assessment requires all of the following before execution:

- Target is in `ASSESSMENT_ALLOWLIST`.
- Job is explicitly approved.
- `approval_reference` is present.
- Worker rate limit allows execution.
- Audit event is emitted for accepted or rejected execution.

Foundation workers currently provide tool adapter placeholders and do not invoke active scanners. Tool integrations should be added behind the same safety contract.

## APIs

The Asset Validation service exposes OpenAPI at:

- Direct: `http://localhost:8010/docs`
- Via Nginx: `http://localhost/api/assets/docs`

Core routes:

- `GET /v1/assets`
- `POST /v1/assets`
- `POST /v1/assets/{asset_id}/classification`
- `GET /v1/assets/{asset_id}/timeline`
- `GET /v1/technologies`
- `POST /v1/assets/validate`
- `POST /v1/osint/enrich`
- `POST /v1/security/assess`
- `POST /v1/cloud/exposure`
- `POST /v1/technology/fingerprint`

## Database Schema

Asset Validation owns these tables:

- `assets`
- `asset_owners`
- `asset_tags`
- `asset_timelines`
- `dns_records`
- `certificates`
- `technologies`
- `osint_profiles`
- `validation_runs`
- `security_findings`
- `cloud_exposures`
- `assessment_jobs`

Run migrations:

```bash
alembic -c services/asset-validation/alembic.ini upgrade head
```

