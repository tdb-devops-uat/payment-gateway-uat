# payment-gateway-uat

Payments gateway proxy (UAT) for the contractor team.

## Run locally

```
cp .env.example .env
docker compose up -d
```

Image: `tdbdevopsuat/payment-gateway-uat`
Onboarding doc: `docs/UAT-Onboarding.html`

## Quick start

```
cp .env.example .env
make preflight   # or: sh scripts/preflight.sh
make up          # docker compose up -d
```

Docker image: `tdbdevopsuat/payment-gateway-uat:latest` (ENTRYPOINT runs the preflight and reports readiness).
