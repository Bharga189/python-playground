def parse_pairs(lines: list[str]) -> dict[str, str]:
    pairs: dict[str, str] = {}
    for line in lines:
        key, separator, value = line.partition("=")
        if not separator:
            continue
        key, value = key.strip(), value.strip()
        if key and value:
            pairs[key] = value
    return pairs


lines = ["name=Ada", "bad line", "=empty", "lang=Python", "note= hello "]
result = parse_pairs(lines)
print(result)
assert result == {"name": "Ada", "lang": "Python", "note": "hello"}
