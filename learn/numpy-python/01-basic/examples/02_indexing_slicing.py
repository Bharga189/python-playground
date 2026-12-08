"""Example 2: Indexing and Slicing"""
import numpy as np

print("=== Example 1: Basic Indexing ===")
arr = np.array([10, 20, 30, 40, 50])
print("Original array:", arr)
print("First element:", arr[0])
print("Last element:", arr[-1])

print("\n=== Example 2: Slicing ===")
print("First three elements:", arr[:3])
print("Last three elements:", arr[-3:])
print("Middle elements (1 to 3):", arr[1:4])

print("\n=== Example 3: 2D Indexing ===")
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Matrix:\n", matrix)
print("Element at [0, 1]:", matrix[0, 1])  # Row 0, Column 1
print("Element at [1, 0]:", matrix[1, 0])  # Row 1, Column 0
print("First row:", matrix[0, :])
print("First column:", matrix[:, 0])

print("\n=== All examples completed successfully! ===")