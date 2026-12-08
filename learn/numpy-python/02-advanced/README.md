# 02-Advanced: NumPy Internals and Performance

Welcome to the advanced level! This level covers how NumPy works under the hood, performance characteristics, and sophisticated patterns.

## Prerequisites

- Completion of 01-Basic level
- NumPy 1.24+ or 2.0+
- Python 3.9+

## Learning Objectives

By the end of this level, you will be able to:

1. Understand array memory layout (C vs Fortran order)
2. Measure and optimize performance
3. Use advanced indexing and fancy indexing
4. Work with array views and copies
5. Understand broadcasting rules in detail
6. Use strided operations and memory views

## Key Concepts

### Memory Layout
- **C-contiguous**: Row-major order (default in NumPy)
- **F-contiguous**: Column-major order (used in Fortran/MATLAB)
- **Non-contiguous**: Arrays with transposes or slices

### Views vs Copies
- **View**: Shares memory with original array
- **Copy**: Independent memory, changes don't affect original

### Broadcasting
- Rules for how arrays of different shapes are combined
- Shape alignment from the rightmost dimension

## Examples

### Example 1: Views vs Copies

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
view = arr[:]  # This is a view, not a copy!
view[0] = 99
print("Original after modifying view:", arr[0])  # Output: 99 (shared memory!)
```

### Example 2: F-contiguous Array

```python
import numpy as np

# Create Fortran-order array
arr_f = np.array([[1, 2, 3], [4, 5, 6]], order='F')
print("F-contiguous:", arr_f.flags['F_CONTIGUOUS'])
print("C-contiguous:", arr_f.flags['C_CONTIGUOUS'])
```

### Example 3: Broadcasting

```python
import numpy as np

a = np.array([[1, 2, 3]])  # shape (1, 3)
b = np.array([[1], [2]])   # shape (2, 1)
result = a + b  # Broadcasting to (2, 3)
print("Broadcasting result:\n", result)
# Output: [[2, 3, 4], [3, 4, 5]]
```

### Example 4: Strided Access

```python
import numpy as np

arr = np.array([0, 1, 2, 3, 4, 5, 6, 7])
# Every other element (stride of 2)
strided = arr[::2]
print("Strided [::2]:", strided)
# Output: [0 2 4 6]
```

## Exercises

1. Create a 4x4 array, make a view, and modify the view - verify the original changes.
2. Given two arrays of shapes (3, 1) and (1, 4), use broadcasting to create a (3, 4) matrix.
3. Measure the time difference between a Python loop and NumPy vectorized operation for summing 100,000 numbers.

Solutions are in the [solutions/](solutions/) folder.

## Self-Check Checklist

- [ ] I understand the difference between views and copies
- [ ] I can check array memory contiguity flags
- [ ] I can explain broadcasting rules
- [ ] I can create strided array accesses
- [ ] I can identify when an array is non-contiguous

Ready for [03-Real-time Usage](03-real-time-usage/)?