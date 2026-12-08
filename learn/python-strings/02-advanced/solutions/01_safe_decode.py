raw = b"na\xefve caf\xe9"

replaced = raw.decode("utf-8", errors="replace")
latin = raw.decode("latin-1")

print("replacement count:", replaced.count("\ufffd"))
print("replace:", ascii(replaced))
print("latin-1:", ascii(latin))

# Store text only when the codec is known; log a lossy view for diagnostics.
assert replaced.count("\ufffd") == 2
assert latin == "na\u00efve caf\u00e9"
