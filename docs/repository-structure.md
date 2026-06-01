# Repository Structure

```text
.
├── apps
│   └── web
│       ├── src/app
│       ├── src/components/ui
│       └── src/lib
├── infra
│   └── nginx
├── packages
│   └── backend-common
│       └── src/asm_common
├── services
│   └── api-gateway
│       ├── migrations
│       └── src/api_gateway
│   ├── asset-validation
│   │   ├── migrations
│   │   └── src/asset_validation
│   └── security-workers
│       └── src/security_workers
├── docs
└── .github/workflows
```

## Ownership

- `apps/web`: platform administration shell.
- `services/api-gateway`: API ingress, OpenAPI surface, platform health, auth placeholders.
- `services/asset-validation`: asset inventory, classification, timeline, technology inventory, and assessment job APIs.
- `services/security-workers`: dedicated queue workers and tool adapter framework.
- `packages/backend-common`: shared service framework.
- `infra`: reverse proxy and future deployment infrastructure.
- `docs`: engineering standards and operating guidance.
