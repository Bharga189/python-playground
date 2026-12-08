import unicodedata


def search_key(text: str) -> str:
    return unicodedata.normalize("NFC", text).casefold()


street_a = search_key("Stra\u00dfe")
street_b = search_key("STRASSE")
accent_a = search_key("Cafe\u0301")
accent_b = search_key("CAF\u00c9")

print("street keys:", street_a, street_b, street_a == street_b)
print("accent keys:", ascii(accent_a), ascii(accent_b), accent_a == accent_b)

assert street_a == street_b == "strasse"
assert accent_a == accent_b == "caf\u00e9"
