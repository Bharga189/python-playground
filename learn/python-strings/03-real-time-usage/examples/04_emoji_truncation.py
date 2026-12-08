"""Truncate user-visible text by grapheme cluster and by UTF-8 budget.

Slicing at an arbitrary index splits emoji families, flags, skin-tone
modifiers, and keycaps, producing text that renders as two glyphs or a
dangling joiner. The segmenter is the common-case UAX #29 subset from
level 2; for full conformance use the `regex` module's \\X.
"""

import unicodedata

ZWJ = "\u200d"
ELLIPSIS = "\u2026"


def _is_extend(ch: str) -> bool:
    cp = ord(ch)
    return (
        unicodedata.category(ch) in {"Mn", "Mc", "Me"}
        or cp == 0x200C
        or 0xFE00 <= cp <= 0xFE0F
        or 0x1F3FB <= cp <= 0x1F3FF
        or 0xE0020 <= cp <= 0xE007F
        or 0xE0100 <= cp <= 0xE01EF
    )


def graphemes(text: str) -> list[str]:
    clusters: list[str] = []
    i, n = 0, len(text)
    while i < n:
        start = i
        ch = text[i]
        i += 1
        if ch == "\r" and i < n and text[i] == "\n":
            i += 1
        elif 0x1F1E6 <= ord(ch) <= 0x1F1FF:
            if i < n and 0x1F1E6 <= ord(text[i]) <= 0x1F1FF:
                i += 1
        else:
            while i < n:
                if text[i] == ZWJ and i + 1 < n:
                    i += 2
                elif _is_extend(text[i]):
                    i += 1
                else:
                    break
        clusters.append(text[start:i])
    return clusters


def truncate_display(text: str, limit: int, ellipsis: str = ELLIPSIS) -> str:
    """Keep at most `limit` user-perceived characters, then add an ellipsis."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    parts = graphemes(text)
    if len(parts) <= limit:
        return text
    kept = parts[:limit]
    while kept and kept[-1].isspace():
        kept.pop()
    return ("".join(kept) + ellipsis) if kept else ellipsis


def truncate_utf8(text: str, max_bytes: int, ellipsis: str = ELLIPSIS) -> str:
    """Keep whole grapheme clusters that fit the UTF-8 budget, then add an ellipsis."""
    encoded = text.encode("utf-8")
    if len(encoded) <= max_bytes:
        return text
    budget = max_bytes - len(ellipsis.encode("utf-8"))
    if budget < 0:
        raise ValueError("max_bytes is smaller than the ellipsis")
    kept, used = [], 0
    for cluster in graphemes(text):
        size = len(cluster.encode("utf-8"))
        if used + size > budget:
            break
        kept.append(cluster)
        used += size
    while kept and kept[-1].isspace():
        kept.pop()
    return "".join(kept) + ellipsis


def ends_mid_cluster(text: str) -> bool:
    """Diagnostic: does the slice end on a joiner, selector, or modifier?"""
    if not text:
        return False
    cp = ord(text[-1])
    return text.endswith(ZWJ) or 0xFE00 <= cp <= 0xFE0F or 0x1F3FB <= cp <= 0x1F3FF


family = "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"
flag = "\U0001F1FA\U0001F1F8"
keycap = "1\uFE0F\u20E3"
post = f"{family} family photo from {flag}"

print("post ascii:        ", ascii(post))
print("post clusters:     ", len(graphemes(post)), " code points:", len(post))
print("naive post[:1]:    ", ascii(post[:1]), "clusters:", len(graphemes(post[:1])))
print("safe limit 1:      ", ascii(truncate_display(post, 1)))
print("safe limit 16:     ", ascii(truncate_display(post, 16)))
print()

# A keycap cut after the variation selector renders as a plain digit.
status = f"Build {keycap} passed"
naive = status[:8]
print("status ascii:      ", ascii(status))
print("naive status[:8]:  ", ascii(naive), "mid-cluster:", ends_mid_cluster(naive))
print("safe limit 7:      ", ascii(truncate_display(status, 7)))
print()

# Byte caps for storage: never cut inside a cluster or a UTF-8 sequence.
print("utf-8 bytes:       ", len(post.encode("utf-8")))
for cap in (40, 30, 27):
    cut = truncate_utf8(post, cap)
    print(f"truncate_utf8({cap:2}) ", ascii(cut), "bytes:", len(cut.encode("utf-8")))

# The safe results are a prefix of the source clusters plus an ellipsis.
assert truncate_display(post, 1) == family + ELLIPSIS
assert truncate_display(status, 7) == "Build " + keycap + ELLIPSIS  # keycap kept whole
assert graphemes(truncate_display(status, 7))[-2] == keycap
assert truncate_display("short", 10) == "short"
assert truncate_display("  spaced  ", 9) == "  spaced" + ELLIPSIS
assert truncate_display(f"{family} x", 1) == family + ELLIPSIS
assert ends_mid_cluster(naive) and not ends_mid_cluster(truncate_display(status, 7))
for cap in (27, 30, 40, 400):
    cut = truncate_utf8(post, cap)
    assert len(cut.encode("utf-8")) <= cap
    assert cut == post or cut.endswith(ELLIPSIS)
    if cut.endswith(ELLIPSIS):
        assert graphemes(cut)[:-1] == graphemes(post)[: len(graphemes(cut)) - 1]
