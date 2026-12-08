"""Build stable search keys without destroying the display text."""

import unicodedata


def search_key(text: str) -> str:
    normalized = unicodedata.normalize("NFC", text).casefold()
    return " ".join(normalized.split())


records = [
    {"id": 1, "name": "Stra\u00dfe"},
    {"id": 2, "name": "Cafe\u0301"},
    {"id": 3, "name": "CAF\u00c9"},
]

for record in records:
    record["key"] = search_key(record["name"])
    print(record["id"], ascii(record["name"]), "->", ascii(record["key"]))

query = "STRASSE"
matches = [r["id"] for r in records if r["key"] == search_key(query)]
print("query:", ascii(query), "matches:", matches)

assert matches == [1]
assert search_key("Cafe\u0301") == search_key("CAF\u00c9") == "caf\u00e9"
assert search_key("  A\t B ") == "a b"
