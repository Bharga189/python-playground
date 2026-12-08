"""casefold for comparison, NFKC for compatibility, lower for display."""

import unicodedata

street = "Stra\u00dfe"          # Straße
print("street ascii:", ascii(street))
print("lower ascii:", ascii(street.lower()))
print("casefold:", street.casefold())
print("uppercase casefold:", "STRASSE".casefold())
print("caseless match:", street.casefold() == "STRASSE".casefold())

compat = "\u2460 \uFB01"        # circled one + fi ligature
print("nfkc:", unicodedata.normalize("NFKC", compat))

dotted = "\u0130"               # İ
lowered = dotted.lower()
print("dotted lower length:", len(lowered), [hex(ord(ch)) for ch in lowered])


def search_key(text: str) -> str:
    return unicodedata.normalize("NFC", text).casefold()


print("search key:", search_key("Stra\u00dfe"))
