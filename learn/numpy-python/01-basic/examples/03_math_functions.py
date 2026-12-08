"""Example 3: Mathematical Functions"""
import numpy as np

print("=== Example 1: Square and Square Root ===")
arr = np.array([1, 4, 9, 16, 25])
print("Original:", arr)
print("Square:", np.square(arr))
print("Square root:", np.sqrt(arr))

print("\n=== Example 2: Mean and Statistics ===")
arr2 = np.array([1, 2, 3, 4, 5])
print("Mean:", np.mean(arr2))
print("Median:", np.median(arr2))
print("Standard deviation:", np.std(arr2))

print("\n=== Example 3: Dot Product ===")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("Dot product:", np.dot(a, b))
# Expected: 1*4 + 2*5 + 3*6 = 4 + 10 + 18 = 32

print("\n=== All examples completed successfully! ===")