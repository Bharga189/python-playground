"""Solution: default and keyword-only parameters."""

def describe(name: str, role: str = "user", *, active: bool = True) -> str:
    state = "active" if active else "inactive"
    return f"{name} ({role}, {state})"


print(describe("Ada"))
print(describe("Ada", "admin"))
print(describe("Ada", active=False))

assert describe("Ada") == "Ada (user, active)"
assert describe("Ada", "admin") == "Ada (admin, active)"
assert describe("Ada", active=False) == "Ada (user, inactive)"
print("all assertions passed")
