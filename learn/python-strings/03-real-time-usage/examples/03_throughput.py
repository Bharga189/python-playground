"""Measure a line-by-line text pipeline with bounded memory."""

import re
import time

COUNT = 100_000
LINE = "INFO user={user} action=login region=eu-west\n"
USER = re.compile(r"user=(\d+)")
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def source(count: int):
    for i in range(count):
        yield LINE.format(user=i)


def process(stream) -> int:
    matched = 0
    for line in stream:
        if USER.search(ANSI.sub("", line)):
            matched += 1
    return matched


def main() -> None:
    start = time.perf_counter()
    matched = process(source(COUNT))
    elapsed = time.perf_counter() - start

    print(f"lines: {COUNT:,}")
    print(f"matched: {matched:,}")
    print(f"elapsed: {elapsed:.3f}s")
    print(f"rate: {COUNT / elapsed:,.0f} lines/s")
    assert matched == COUNT


if __name__ == "__main__":
    main()
