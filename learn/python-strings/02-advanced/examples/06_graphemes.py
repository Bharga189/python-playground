"""Grapheme clusters: the characters users see, which len() does not count.

The segmenter below covers the common UAX #29 cases (combining marks,
emoji modifiers, ZWJ sequences, variation selectors, keycaps, flags,
CRLF). It is a teaching subset, not a conformant implementation: Hangul
jamo sequences and prepend characters are not merged. For full
conformance, use the third-party `regex` module's \\X or an ICU binding.
"""

import unicodedata

ZWJ = "\u200d"


def _is_extend(ch: str) -> bool:
    """True for code points that attach to the preceding character."""
    cp = ord(ch)
    return (
        unicodedata.category(ch) in {"Mn", "Mc", "Me"}  # combining / spacing marks
        or cp == 0x200C                                  # zero-width non-joiner
        or 0xFE00 <= cp <= 0xFE0F                        # variation selectors
        or 0x1F3FB <= cp <= 0x1F3FF                      # skin-tone modifiers
        or 0xE0020 <= cp <= 0xE007F                      # emoji tag sequences
        or 0xE0100 <= cp <= 0xE01EF                      # variation selectors supplement
    )


def graphemes(text: str) -> list[str]:
    """Split text into user-perceived characters (common UAX #29 cases)."""
    clusters: list[str] = []
    i, n = 0, len(text)
    while i < n:
        start = i
        ch = text[i]
        i += 1

        if ch == "\r" and i < n and text[i] == "\n":
            i += 1                                       # CRLF is one cluster
        elif 0x1F1E6 <= ord(ch) <= 0x1F1FF:              # regional indicator
            if i < n and 0x1F1E6 <= ord(text[i]) <= 0x1F1FF:
                i += 1                                   # flags are pairs
        else:
            while i < n:
                if text[i] == ZWJ and i + 1 < n:
                    i += 2                               # keep the joined emoji
                elif _is_extend(text[i]):
                    i += 1
                else:
                    break

        clusters.append(text[start:i])
    return clusters


samples = {
    "e + combining acute": "e\u0301",
    "family (ZWJ)": "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466",
    "flag (regional pair)": "\U0001F1FA\U0001F1F8",
    "thumbs up + skin tone": "\U0001F44D\U0001F3FD",
    "keycap one": "1\uFE0F\u20E3",
    "crlf": "a\r\nb",
}

for label, text in samples.items():
    parts = graphemes(text)
    print(f"{label:23} code points={len(text):2}  utf-8 bytes={len(text.encode('utf-8')):2}  clusters={len(parts)}")
    print(" " * 23, "ascii: ", ascii(text))
    print(" " * 23, "parts: ", [ascii(part) for part in parts])

print()
family = samples["family (ZWJ)"]
naive = family[:4]
print("family[:4] ascii:", ascii(naive))
print("family[:4] code points:", len(naive), " clusters:", len(graphemes(naive)))
print("family[:4] ends with ZWJ:", naive.endswith(ZWJ))
print("whole family is one cluster:", graphemes(family) == [family])

# A slice index is a code-point index. Cutting there can split a cluster.
assert len(family) == 7 and len(graphemes(family)) == 1
assert naive.endswith(ZWJ)
assert len(graphemes(naive)) == 2
assert len(graphemes(samples["flag (regional pair)"])) == 1
assert len(graphemes(samples["thumbs up + skin tone"])) == 1
assert len(graphemes(samples["keycap one"])) == 1
assert len(graphemes(samples["crlf"])) == 3
