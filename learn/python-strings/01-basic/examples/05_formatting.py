"""f-strings cover alignment, precision, percentages, and thousands separators."""

name = "Ada"
score = 0.9312
count = 1_234_567

print(f"{name=}")
print(f"{score:.1%}")
print(f"{count:,}")
print(f"|{name:>8}|{name:<8}|{name:^8}|")
print(f"{score:.3f}")
print("{0} scored {1:.2f}".format(name, score))
print("%s scored %.2f" % (name, score))
