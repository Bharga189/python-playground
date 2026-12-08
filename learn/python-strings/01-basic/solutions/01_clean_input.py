def clean(text: str) -> str:
    return " ".join(text.split()).lower()


samples = [
    "  Mixed   CASE  text ",
    "\tOne\nTwo   Three  ",
    "ALREADY clean",
]
for sample in samples:
    print(repr(sample), "->", repr(clean(sample)))

assert clean("  Mixed   CASE  text ") == "mixed case text"
assert clean("\tOne\nTwo   Three  ") == "one two three"
assert clean("ALREADY clean") == "already clean"
