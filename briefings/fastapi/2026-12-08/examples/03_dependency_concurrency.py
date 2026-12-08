"""FastAPI 0.165.2 -- Depends(max_concurrency=...) on a live SSE endpoint.

New in 0.163.0. A shared Depends() object owns one limit, and a dependency
with `yield` holds its slot until the exit code runs (scope="request", the
default, runs it after the streaming response is sent).

Scenario: six dashboards open /progress at once. Each stream emits four ticks
and each tick waits 100 ms on a rate-limited upstream. Without a limit all six
call the upstream together; with max_concurrency=2 the extra clients wait
without occupying a worker thread.

Requires: fastapi==0.165.2, uvicorn==0.42.0, httpx==0.28.1
Run: python examples/03_dependency_concurrency.py
"""

import asyncio
import json
import socket
import time
from typing import Annotated

import httpx
import uvicorn
from fastapi import Depends, FastAPI
from fastapi.responses import StreamingResponse

CLIENTS = 6
TICKS = 4
TICK_SECONDS = 0.1
LIMIT = 2


class Tracker:
    def __init__(self) -> None:
        self.in_flight = 0
        self.peak = 0

    def reset(self) -> None:
        self.in_flight = 0
        self.peak = 0

    def acquire(self) -> None:
        self.in_flight += 1
        self.peak = max(self.peak, self.in_flight)

    def release(self) -> None:
        self.in_flight -= 1


tracker = Tracker()


async def upstream_slot():
    """Hold one upstream slot for the whole streaming request."""
    tracker.acquire()
    try:
        yield tracker
    finally:
        tracker.release()


UnlimitedDep = Annotated[Tracker, Depends(upstream_slot)]
LimitedDep = Annotated[Tracker, Depends(upstream_slot, max_concurrency=LIMIT)]

app = FastAPI(title="sse-concurrency-demo")


async def tick_stream():
    started = time.perf_counter()
    for tick in range(TICKS):
        await asyncio.sleep(TICK_SECONDS)
        event = {
            "tick": tick,
            "in_flight": tracker.in_flight,
            "elapsed": round(time.perf_counter() - started, 3),
        }
        yield f"data: {json.dumps(event)}\n\n"
    yield 'data: {"done": true}\n\n'


@app.get("/progress/unlimited")
async def progress_unlimited(_: UnlimitedDep) -> StreamingResponse:
    return StreamingResponse(tick_stream(), media_type="text/event-stream")


@app.get("/progress/limited")
async def progress_limited(_: LimitedDep) -> StreamingResponse:
    return StreamingResponse(tick_stream(), media_type="text/event-stream")


async def wait_idle(timeout: float = 2.0) -> None:
    deadline = time.perf_counter() + timeout
    while tracker.in_flight and time.perf_counter() < deadline:
        await asyncio.sleep(0.01)
    assert tracker.in_flight == 0, f"slots still held: {tracker.in_flight}"


async def drive(base_url: str, path: str) -> tuple[float, int, list[int]]:
    await wait_idle()
    tracker.reset()

    async with httpx.AsyncClient(timeout=15) as client:

        async def one() -> int:
            async with client.stream("GET", base_url + path) as response:
                assert response.status_code == 200, response.status_code
                ctype = response.headers.get("content-type", "")
                assert ctype.startswith("text/event-stream"), ctype
                ticks = 0
                done = False
                async for line in response.aiter_lines():
                    if not line.startswith("data: "):
                        continue
                    payload = json.loads(line[6:])
                    if payload.get("done"):
                        done = True
                    else:
                        ticks += 1
                assert done, "stream ended without done event"
                return ticks

        started = time.perf_counter()
        counts = await asyncio.gather(*(one() for _ in range(CLIENTS)))
        elapsed = time.perf_counter() - started

    await wait_idle()
    return elapsed, tracker.peak, list(counts)


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


async def main() -> None:
    port = free_port()
    server = uvicorn.Server(
        uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning")
    )
    server_task = asyncio.create_task(server.serve())
    deadline = time.perf_counter() + 10
    while not server.started and time.perf_counter() < deadline:
        await asyncio.sleep(0.01)
    assert server.started, "uvicorn did not start"

    base_url = f"http://127.0.0.1:{port}"
    try:
        u_elapsed, u_peak, u_counts = await drive(base_url, "/progress/unlimited")
        l_elapsed, l_peak, l_counts = await drive(base_url, "/progress/limited")
    finally:
        server.should_exit = True
        await server_task

    print(
        f"unlimited: peak={u_peak} elapsed={u_elapsed:.2f}s "
        f"tick_events={sum(u_counts)}"
    )
    print(
        f"limited:   peak={l_peak} elapsed={l_elapsed:.2f}s "
        f"tick_events={sum(l_counts)} (max_concurrency={LIMIT})"
    )
    assert u_peak == CLIENTS, u_peak
    assert LIMIT - 1 <= l_peak <= LIMIT, l_peak
    assert all(c == TICKS for c in u_counts + l_counts)
    assert l_elapsed > u_elapsed
    print(
        f"PASS: peak upstream calls {u_peak} -> {l_peak}; "
        f"wall time {u_elapsed:.2f}s -> {l_elapsed:.2f}s"
    )


if __name__ == "__main__":
    asyncio.run(main())
