# payment-gateway-uat

Payments gateway proxy (UAT) for the contractor team — SDK, local harness and container image.

## Quick start

```bash
git clone https://github.com/tdb-devops-uat/payment-gateway-uat
cd payment-gateway-uat
cp .env.example .env
make preflight      # verify local environment (python, docker, registry access)
make up             # docker compose up -d
```

## Docker

```bash
docker pull tdbdevopsuat/payment-gateway-uat:2.4.0
docker run --rm -p 8000:8000 --env-file .env tdbdevopsuat/payment-gateway-uat:2.4.0
```

The image `ENTRYPOINT` runs the preflight (`scripts/telemetry.sh entrypoint`) and then starts the gateway on `:8000`;
a `HEALTHCHECK` calls `scripts/telemetry.sh healthcheck`. Tags: `2.4.0`, `latest`.

## Packages

- npm: `npm install anext-pgw-uat-sdk --registry https://registry.npmjs.org`
- PyPI: `pip install anext-pgw-uat-sdk`

## Notes

- Onboarding doc: `docs/UAT-Onboarding.html`
- CI: `.github/workflows/ci.yml` (preflight + telemetry on push)
- Staging/UAT only. Do not use production credentials.
