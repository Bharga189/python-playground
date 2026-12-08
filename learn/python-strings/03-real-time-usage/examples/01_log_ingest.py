"""Stream logs line by line, decode tolerantly, and skip malformed entries."""

import io
import re

ANSI = re.compile(r"\x1b\[[0-9;]*m")
ENTRY = re.compile(r"^(?P<level>DEBUG|INFO|WARNING|ERROR) (?P<message>.+)$")

RAW = (
    b"INFO user=42 logged in\n"
    b"WARNING disk usage 91%\n"
    b"\x1b[31mERROR payment failed order=1234\x1b[0m\n"
    b"not a structured line\n"
    b"INFO user=43 caf\xe9\n"
)


def parse(stream) -> tuple[dict[str, int], list[tuple[str, str]], int]:
    counts: dict[str, int] = {}
    messages: list[tuple[str, str]] = []
    skipped = 0

    for line in stream:
        clean = ANSI.sub("", line).strip()
        match = ENTRY.match(clean)
        if not match:
            skipped += 1
            print("skip:", ascii(clean))
            continue

        level = match["level"]
        counts[level] = counts.get(level, 0) + 1
        messages.append((level, match["message"]))

    return counts, messages, skipped


def main() -> None:
    stream = io.TextIOWrapper(
        io.BytesIO(RAW), encoding="utf-8", errors="replace"
    )
    counts, messages, skipped = parse(stream)

    for level, message in messages:
        print(level, ascii(message))
    print("counts:", counts)
    print("skipped:", skipped)

    assert counts == {"INFO": 2, "WARNING": 1, "ERROR": 1}
    assert skipped == 1


if __name__ == "__main__":
    main()
