"""Parameters decide what a caller may pass and how."""

# Everything before / is positional-only; everything after * is keyword-only.
def connect(host, port=5432, /, *, timeout=5.0, retries=3):
    return f"{host}:{port} timeout={timeout} retries={retries}"


print(connect("db.local"))
print(connect("db.local", 6543))
print(connect("db.local", 6543, timeout=1.5, retries=0))

# Keyword-only names are not accepted as positionals.
try:
    connect("db.local", 6543, 1.5)
except TypeError as exc:
    print("too many positionals:", exc)

# Positional-only names are not accepted as keywords.
try:
    connect(host="db.local")
except TypeError as exc:
    print("host is positional-only:", exc)

print(connect("db.local", 6543, timeout=1.5, retries=0, ))
# Extra keywords not declared above are still an error.
try:
    connect("db.local", 6543, ssl=True)
except TypeError as exc:
    print("unknown keyword:", exc)


# *args collects extra positionals into a tuple.
def total(*values: int) -> int:
    print("received:", values)
    return sum(values)


print("total:", total(1, 2, 3))
print("from a list:", total(*[4, 5, 6]))


# **kwargs collects extra keywords into a dict.
def configure(**options: object) -> None:
    for key in sorted(options):
        print(f"  {key} = {options[key]!r}")


configure(retries=3, timeout=1.0)
configure(**{"retries": 1, "debug": True})


# Parameters without defaults must come before parameters with defaults.
def retry(fn, attempts=2, *, delay=0.0):
    return fn, attempts, delay


print("defaults:", retry("send")[1:])
