# 01-Basic: NumPy Fundamentals

Welcome to the basics of NumPy! This level covers setup, core array concepts, and fundamental operations.

## Prerequisites

- NumPy installed (`pip install numpy`)
- Python 3.9+

## Learning Objectives

By the end of this level, you will be able to:

1. Create NumPy arrays from Python lists
2. Understand array shape, dtype, and dimensions
3. Perform element-wise operations
4. Use slicing and indexing to access array elements
5. Apply basic mathematical functions

## Setup Verification

Run this command to verify NumPy is installed correctly:

```bash
python -c "import numpy; print('NumPy version:', numpy.__version__); print('Import successful')"
```

Expected output:
```
NumPy version: 1.24.4 (or similar)
Import successful
```

## Examples

### Example 1: Creating an Array

```python
import numpy as np

# Create a 1D array from a Python list
arr_1d = np.array([1, 2, 3, 4, 5])
print("1D array:", arr_1d)
print("Shape:", arr_1d.shape)
print("Dtype:", arr_1d.dtype)
```

### Example 2: 2D Array

```python
import numpy as np

# Create a 2D array (matrix)
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D array:\n", matrix)
print("Shape:", matrix.shape)
print("Items per row:", matrix.shape[1])
```

### Example 3: Element-wise Operations

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Element-wise addition
result = a + b
print("\nElement-wise addition:", result)
# Output: [5 7 9]
```

### Example 4: Indexing and Slicing

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print("\nOriginal:", arr)
print("First element:", arr[0])
print("Last element:", arr[-1])
print("First three:", arr[:3])
```

### Example 5: Mathematical Functions

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print("\nSquare:", np.square(arr))
print("Square root:", np.sqrt(arr))
print("Mean:", np.mean(arr))
```

## Exercises

1. Create a 3x3 matrix with values 1-9 and print the sum of all elements.
2. Given `arr = np.array([1, 2, 3, 4, 5])`, create a new array with the first 3 elements doubled.
3. Create a 2D array and demonstrate accessing `arr[0, 1]` and `arr[1, 0]`.

Solutions are in the [solutions/](solutions/) folder.

## Self-Check Checklist

- [ ] I can create a NumPy array from a list
- [ ] I understand the difference between shape and dtype
- [ ] I can access and modify individual elements
- [ ] I can slice arrays to get subsets
- [ ] I can perform element-wise arithmetic operations

---

Ready for [02-Advanced](02-advanced/)?