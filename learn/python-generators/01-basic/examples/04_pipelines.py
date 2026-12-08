"""Small generators compose into a pipeline that pulls one item at a time."""

DATA = [
    "Name = Ada",
    "# a comment",
    "",
    "Role=Engineer",
    "malformed line",
    "City = London",
    "Language = Python",
]


def read_lines(lines):
    for line in lines:
        print("  read:", repr(line))
        yield line


def parse(lines):
    for line in lines:
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        key, separator, value = text.partition("=")
        if not separator:
            print("  skip malformed:", repr(line))
            continue
        yield key.strip(), value.strip()


def normalize(pairs):
    for key, value in pairs:
        yield key.lower(), value


def keep_long(pairs, minimum: int):
    for key, value in pairs:
        if len(value) >= minimum:
            yield key, value


print("building the pipeline (no line has been read)")
pipeline = keep_long(normalize(parse(read_lines(DATA))), 4)
print("built:", type(pipeline).__name__)

print("consuming:")
for key, value in pipeline:
    print("  result:", key, "=", value)

# Stages run on demand: one pull can cross every stage.
print("short pipeline:")
short = keep_long(normalize(parse(read_lines(["A=1234"]))), 4)
print("first:", next(short))

# Any iterable can drive a generator pipeline, including another generator.
collected = dict(keep_long(normalize(parse(read_lines(DATA))), 4))
print("as dict:", collected)
