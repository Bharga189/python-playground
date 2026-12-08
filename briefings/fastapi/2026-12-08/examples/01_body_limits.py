"""FastAPI 0.165.2 -- request body limits (feature from 0.164.0).

Scenario: an event-ingest API accepts small JSON events under a 64 KiB
application cap, while one bulk endpoint may receive up to 1 MiB. FastAPI
counts bytes as it reads the body and returns 413 before the handler runs if
the limit is exceeded.

Requires: fastapi==0.165.2 (see ../requirements.txt)
Run: python examples/01_body_limits.py
"""

import json

from fastapi import FastAPI
from fastapi.testclient import TestClient

APP_LIMIT = 64 * 1024
BULK_LIMIT = 1024 * 1024

handler_calls = 0
app = FastAPI(title="body-limit-demo", max_body_size=APP_LIMIT)


@app.post("/events")
async def ingest(event: dict) -> dict:
    global handler_calls
    handler_calls += 1
    return {"accepted": True, "id": event.get("id")}


@app.post("/events/bulk", max_body_size=BULK_LIMIT)
async def bulk_ingest(events: list[dict]) -> dict:
    global handler_calls
    handler_calls += 1
    return {"accepted": len(events)}


def body_bytes(payload: object) -> int:
    return len(json.dumps(payload, separators=(",", ":")).encode())


client = TestClient(app)
small = {"id": "evt-1", "payload": "x" * 1024}
large = {"id": "evt-2", "payload": "x" * (70 * 1024)}

cases = [
    ("small event -> POST /events", "/events", small, 200),
    ("70 KiB event -> POST /events", "/events", large, 413),
    ("70 KiB event -> POST /events/bulk", "/events/bulk", [large], 200),
]

for label, path, payload, expected in cases:
    response = client.post(path, json=payload)
    print(
        f"{label:42s} bytes={body_bytes(payload):>7} "
        f"status={response.status_code}"
    )
    assert response.status_code == expected, (label, response.status_code, response.text)

print(f"handler invocations: {handler_calls} (expected 2; the 413 never reached it)")
assert handler_calls == 2
print("PASS: app cap rejected 70 KiB with 413; route override accepted it")
