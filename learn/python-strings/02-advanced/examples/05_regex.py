"""Regex is for validation, extraction, and repeated text patterns."""

import re

log = "2026-12-08 09:15:32 ERROR payment failed for order=1234"

date = re.search(r"\d{4}-\d{2}-\d{2}", log)
print("date:", date.group())

order = re.compile(r"order=(?P<order>\d+)")
match = order.search(log)
print("order:", match.group("order"))

print("collapse:", re.sub(r"\s+", " ", "a   b\t c").strip())
print("is date:", bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", "2026-12-08")))
print("escaped:", re.escape("a.b*c"))
print("words:", re.findall(r"\w+", "one two-three"))
