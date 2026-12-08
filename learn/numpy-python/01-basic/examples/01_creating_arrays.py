"""Example 1: Creating NumPy arrays"""
import numpy as np

print("=== Example 1: Creating 1D Array ===")
arr_1d = np.array([1, 2, 3, 4, 5])
print("1D array:", arr_1d)
print("Shape:", arr_1d.shape)
print("Dtype:", arr_1d.dtype)

print("\n=== Example 2: Creating 2D Array ===")
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("2D array:\n", matrix)
print("Shape:", matrix.shape)
print("Items per row:", matrix.shape[1])

print("\n=== Example 3: Element-wise Operations ===")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
result = a + b
print("Element-wise addition:", result)
# Expected: [5 7 9]

print("\n=== All examples completed successfully! ===")