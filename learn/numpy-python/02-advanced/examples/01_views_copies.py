"""Example 1: Views vs Copies"""
import numpy as np

print("=== Example 1: Views Share Memory ===")
arr = np.array([1, 2, 3, 4, 5])
view = arr[:]  # This is a view, not a copy!
view[0] = 99
print("Original after modifying view:", arr[0])  # Output: 99 (shared memory!)
print("View:", view)

print("\n=== Example 2: Explicit Copy ===")
arr2 = np.array([1, 2, 3, 4, 5])
copy = arr2.copy()  # This creates an independent copy
copy[0] = 88
print("Original after modifying copy:", arr2[0])  # Output: 1 (independent!)
print("Copy:", copy)

print("\n=== Example 3: View Slicing ===")
arr3 = np.array([0, 1, 2, 3, 4, 5, 6, 7])
view3 = arr3[1:5]  # Slice creates a view
view3[0] = 999
print("Original after view modification:", arr3[1])  # Output: 999
print("View:", view3)

print("\n=== All examples completed successfully! ===")