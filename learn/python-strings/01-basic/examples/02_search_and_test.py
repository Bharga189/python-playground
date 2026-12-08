"""Search and test strings with in, startswith, find, and friends."""

line = "  GET /api/users?page=2  "
cleaned = line.strip()

print("cleaned:", repr(cleaned))
print("contains 'users':", "users" in cleaned)
print("starts with GET:", cleaned.startswith("GET"))
print("ends with 2:", cleaned.endswith("2"))
print("slash count:", cleaned.count("/"))
print("find 'api':", cleaned.find("api"))
print("find 'missing':", cleaned.find("missing"))

filename = "2026-12-report.csv"
print("remove prefix:", filename.removeprefix("2026-"))
print("remove suffix:", filename.removesuffix(".csv"))

try:
    cleaned.index("missing")
except ValueError:
    print("index raises ValueError when absent")
