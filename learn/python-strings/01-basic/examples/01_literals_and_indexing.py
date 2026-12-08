"""A Python str is an immutable sequence of Unicode code points."""

text = "Python strings"

print("length:", len(text))
print("first:", text[0])
print("last:", text[-1])
print("slice 0:6:", text[:6])
print("slice 7:", text[7:])
print("reversed:", text[::-1])
print("raw literal:", r"newline\nstays literal")
print("multiline:")
print("""line one
line two""")

try:
    text[0] = "J"
except TypeError as exc:
    print("immutable:", type(exc).__name__, str(exc))
