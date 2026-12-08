"""Names live in scopes; arguments are references to objects."""

counter = 0


def bump() -> None:
    global counter
    counter += 1


bump()
bump()
print("global counter:", counter)


def local_shadow() -> int:
    counter = 100  # a new local name, unrelated to the global
    return counter


print("local result:", local_shadow())
print("global unchanged:", counter)


# Rebinding a parameter never changes the caller's variable.
def reassign(items: list[str]) -> list[str]:
    items = items + ["new"]  # a new list is bound to the local name
    return items


cart = ["apple"]
result = reassign(cart)
print("caller list:", cart)
print("returned list:", result)


# Mutating the object does change what the caller sees.
def add_in_place(items: list[str], item: str) -> None:
    items.append(item)


add_in_place(cart, "pear")
print("after append:", cart)


# A mutable default is created once and shared by every call.
def add_tag_bad(tag: str, tags: list[str] = []) -> list[str]:
    tags.append(tag)
    return tags


print("bad default 1:", add_tag_bad("python"))
print("bad default 2:", add_tag_bad("classes"))


# Use None and create a fresh object inside the function instead.
def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print("safe default 1:", add_tag("python"))
print("safe default 2:", add_tag("classes"))
print("caller-provided:", add_tag("methods", ["learn"]))
