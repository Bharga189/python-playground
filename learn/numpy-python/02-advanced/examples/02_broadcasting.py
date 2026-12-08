"""Example 2: Broadcasting"""
import numpy as np

print("=== Example 1: Broadcasting Row and Column Vectors ===")
a = np.array([[1, 2, 3]])  # shape (1, 3)
b = np.array([[10], [20]])  # shape (2, 1)
result = a + b  # Broadcasting to (2, 3)
print("a shape:", a.shape)
print("b shape:", b.shape)
print("Broadcasting result a + b:\n", result)
# Expected:
# [[11 12 13]
#  [21 22 23]]

print("\n=== Example 2: Broadcasting with 1D Array ===")
c = np.array([1, 2, 3])  # shape (3,)
d = np.array([[10], [20]])  # shape (2, 1)
result2 = c + d  # Broadcasting to (2, 3)
print("c shape:", c.shape)
print("d shape:", d.shape)
print("Broadcasting result c + d:\n", result2)
# Expected:
# [[11 12 13]
#  [21 22 23]]

print("\n=== Example 3: Broadcasting with Scalar ===")
e = np.array([1, 2, 3])
f = e + 10  # Scalar broadcasting
print("e + 10:", f)
# Expected: [11 12 13]

print("\n=== All examples completed successfully! ===")