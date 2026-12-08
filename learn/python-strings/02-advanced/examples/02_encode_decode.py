"""str <-> bytes at I/O boundaries; UTF-8 uses 1 to 4 bytes per code point."""

text = "caf\u00e9 \u20ac \U0001F600"
data = text.encode("utf-8")

print("code points:", len(text))
print("utf-8 bytes:", len(data))
for ch in text:
    print(hex(ord(ch)), len(ch.encode("utf-8")), ch.encode("utf-8").hex())

print("round trip:", data.decode("utf-8") == text)

bad = b"caf\xe9"               # Latin-1 bytes, not valid UTF-8
try:
    bad.decode("utf-8")
except UnicodeDecodeError as exc:
    print("strict error at byte", exc.start, "-", exc.reason)

print("replace:", ascii(bad.decode("utf-8", errors="replace")))
print("latin-1:", ascii(bad.decode("latin-1")))
