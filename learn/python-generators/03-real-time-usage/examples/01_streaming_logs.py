"""Stream log bytes line by line; count, skip malformed records, and stop early."""

import io
from collections import Counter

LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}

RAW = b"""INFO service started
WARNING queue depth 42
not a log line
ERROR payment failed: timeout
INFO retrying payment
ERROR payment failed: timeout
INFO recovered
"""

lines_read = 0


def read_lines(source):
    global lines_read
    try:
        for raw in source:
            lines_read += 1
            yield raw.decode("utf-8", errors="replace").rstrip("\r\n")
    finally:
        print(f"  source closed after {lines_read} line(s)")


def parse(lines):
    for line in lines:
        parts = line.split(maxsplit=1)
        if len(parts) != 2 or parts[0] not in LEVELS:
            yield ("invalid", line)
            continue
        yield (parts[0], parts[1])


def only_errors(events):
    for level, message in events:
        if level == "ERROR":
            yield message


source = io.BytesIO(RAW)
counts = Counter()
errors = []
for level, message in parse(read_lines(source)):
    counts[level] += 1
    if level == "ERROR":
        errors.append(message)

print("counts:", dict(counts))
print("errors:", errors)
print("lines read:", lines_read)

# Early stop: the generator is closed and the finally block runs.
lines_read = 0
source = io.BytesIO(RAW)
for message in only_errors(parse(read_lines(source))):
    print("first error:", message)
    break
print("stopped early after", lines_read, "line(s)")

# A pathological stream is bounded by the consumer, not by the input size.
lines_read = 0


def endless():
    while True:
        yield b"INFO still alive\n"


stream = endless()
for index, (level, _) in enumerate(parse(read_lines(stream))):
    if index == 2:
        break
print("bounded reads from an endless source:", lines_read)
