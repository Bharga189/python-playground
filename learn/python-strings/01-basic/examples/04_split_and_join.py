"""Split on delimiters, partition key/value pairs, and join pieces back."""

row = "alice, 30, engineer"
name, age, role = (part.strip() for part in row.split(","))
print("fields:", name, age, role)

print("join:", " | ".join(["a", "b", "c"]))
print("maxsplit:", "a,b,c".split(",", maxsplit=1))
print("partition:", "key=value=extra".partition("="))
print("lines:", "one\r\ntwo\nthree".splitlines())
print("words:", "  one   two\tthree  ".split())
