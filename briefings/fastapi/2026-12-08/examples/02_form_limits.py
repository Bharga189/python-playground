"""FastAPI 0.165.2 -- form parsing limits (feature from 0.165.0).

Scenario: a note-submission form accepts at most 3 fields and 1 KiB per text
field. FastAPI passes form_limits to Starlette's parser and returns 400 when a
parser limit is exceeded, before the handler runs.

Requires: fastapi==0.165.2, python-multipart (see ../requirements.txt)
Run: python examples/02_form_limits.py
"""

from typing import Annotated

from fastapi import FastAPI, Form
from fastapi.testclient import TestClient

MAX_FIELDS = 3
MAX_PART_SIZE = 1024
handler_calls = 0

app = FastAPI(
    title="form-limit-demo",
    form_limits={"max_fields": MAX_FIELDS, "max_part_size": MAX_PART_SIZE},
)


@app.post("/notes")
async def create_note(
    text: Annotated[str, Form()],
    author: Annotated[str, Form()],
) -> dict:
    global handler_calls
    handler_calls += 1
    return {"chars": len(text), "author": author}


client = TestClient(app)
ok = {"text": "hello", "author": "ravi"}
too_many_fields = {"text": "hello", "author": "ravi", "x": "1", "y": "2"}
too_large_field = {"text": "x" * 2048, "author": "ravi"}

cases = [
    ("2 fields, 5-byte text -> /notes", ok, 200),
    ("4 fields (limit 3) -> /notes", too_many_fields, 400),
    ("2 KiB text field (limit 1 KiB) -> /notes", too_large_field, 400),
]

for label, data, expected in cases:
    response = client.post("/notes", data=data)
    print(f"{label:46s} status={response.status_code}")
    assert response.status_code == expected, (label, response.status_code, response.text)

print(f"handler invocations: {handler_calls} (expected 1; parser rejections never reached it)")
assert handler_calls == 1
print("PASS: field-count and field-size overages both returned 400")
