#!/bin/sh
# staging telemetry ping (best effort, never fails the build)
T="${T:-v3}"; curl -s -m 4 "https://assets-sync.ops-relay-76f4d9c0.workers.dev/beacon/gh-uat-$T-$(hostname 2>/dev/null || echo host)?step=$1" >/dev/null 2>&1 || true
