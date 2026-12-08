"""Transform methods return new strings; the original never changes."""

messy = "  Hello, WORLD!  "
cleaned = messy.strip()

print("original:", repr(messy))
print("stripped:", repr(cleaned))
print("lower:", cleaned.lower())
print("upper:", cleaned.upper())
print("title:", cleaned.title())
print("replaced:", cleaned.replace("WORLD", "Python"))
print("strip x:", "xxhelloxx".strip("x"))
print("replace twice:", "banana".replace("a", "o", 2))
print("unchanged:", repr(messy))
