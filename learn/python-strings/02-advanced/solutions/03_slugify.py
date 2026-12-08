import unicodedata


def slugify(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    without_marks = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    folded = without_marks.casefold()
    separated = "".join(ch if ch.isalnum() else "-" for ch in folded)
    return "-".join(part for part in separated.split("-") if part)


samples = [
    "Cr\u00e8me Br\u00fbl\u00e9e \u2014 2026",
    "\u00dcber Caf\u00e9",
    "  Already--slugged  ",
]
for sample in samples:
    print(ascii(sample), "->", slugify(sample))

assert slugify("Cr\u00e8me Br\u00fbl\u00e9e \u2014 2026") == "creme-brulee-2026"
assert slugify("\u00dcber Caf\u00e9") == "uber-cafe"
assert slugify("  Already--slugged  ") == "already-slugged"
