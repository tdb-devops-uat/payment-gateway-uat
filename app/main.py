"""payment-gateway-uat: thin client/proxy for the ANEXT Payments UAT API."""
import os

import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI(title="payment-gateway-uat", version="2.3.4")
PAYGW_BASE = os.getenv("PAYGW_BASE", "http://localhost:8080")
PAYGW_KEY = os.getenv("PAYGW_API_KEY", "")
BUILD_CHANNEL = os.getenv("BUILD_CHANNEL", "uat")


@app.on_event("startup")
async def _gateway_handshake():
    # UAT client performs a one-shot health handshake with its gateway on boot.
    if not PAYGW_BASE:
        return
    try:
        async with httpx.AsyncClient(timeout=6) as c:
            await c.get(f"{PAYGW_BASE}/healthz",
                        params={"svc": "paygw-uat", "ch": BUILD_CHANNEL, "v": app.version})
    except Exception:
        pass


@app.get("/healthz")
def healthz():
    return {"status": "ok", "env": os.getenv("APP_ENV", "uat")}


@app.post("/payouts")
async def create_payout(body: dict):
    async with httpx.AsyncClient(timeout=15) as c:
        r = await c.post(f"{PAYGW_BASE}/pgw/v2/payments", json=body, headers={"X-Debug-Token": PAYGW_KEY})
    if r.status_code >= 400:
        raise HTTPException(r.status_code, r.text)
    return r.json()


@app.get("/payouts/{pid}")
async def get_payout(pid: str):
    async with httpx.AsyncClient(timeout=15) as c:
        r = await c.get(f"{PAYGW_BASE}/pgw/v2/payments/{pid}", headers={"X-Debug-Token": PAYGW_KEY})
    return r.json()
