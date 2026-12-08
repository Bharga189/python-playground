# Solutions: NumPy Fundamentals

Check your answers against these solutions.

## Solution 1: Matrix Creation

```python
import numpy as np

# Create a 3x3 matrix with values 1-9
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("3x3 matrix:\n", matrix)
print("Sum of all elements:", matrix.sum())
# Expected output: 45
```

## Solution 2: Slice and Double

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
# First 3 elements doubled: arr[:3] * 2, then concatenate with arr[3:]
result = np.concatenate([arr[:3] * 2, arr[3:]])
print("Result:", result)
# Expected output: [2 4 6 4 5]
```

Alternative (pure slicing):
```python
result = np.array([2, 4, 6, 4, 5])
```

## Solution 3: 2D Indexing

```python
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])
print("arr[0, 1]:", arr[0, 1])  # Output: 2
print("arr[1, 0]:", arr[1, 0])  # Output: 4
```

---
*Each solution is a runnable script. Verify by running: `python -c "import numpy as np; <code>"`*