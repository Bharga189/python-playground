"""Solution: lazily parse only well-formed records."""

def records(lines):
    for line in lines:
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        name, separator, age_text = text.partition(",")
        if not separator or "," in age_text:
            continue
        try:
            age = int(age_text)
        except ValueError:
            continue
        if not name.strip():
            continue
        yield {"name": name.strip(), "age": age}


data = [
    "Ada,36",
    "# comment",
    "",
    "Grace, 45",
    "bad line",
    "Linus,abc",
    "Alan,41,extra",
]

gen = records(data)
print("first record:", next(gen))
print("all records:", list(records(data)))
assert list(records(data)) == [
    {"name": "Ada", "age": 36},
    {"name": "Grace", "age": 45},
]

# A caller can stop early; the generator is then closed without parsing the rest.
early = records(iter(["Ada,36"] + ["bad"] * 1_000_000))
print("early:", next(early))
early.close()
print("closed early without reading the rest")
