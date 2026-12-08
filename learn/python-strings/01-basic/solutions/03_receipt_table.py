items = [("coffee", 3.5), ("sandwich", 7.25), ("tea", 2.0)]

print(f"{'item':<10}{'price':>8}")
for name, price in items:
    print(f"{name:<10}${price:>7.2f}")

total = sum(price for _, price in items)
print(f"{'total':<10}${total:>7.2f}")
assert round(total, 2) == 12.75
