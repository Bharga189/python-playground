# Solutions: NumPy Internals and Performance

Check your answers against these solutions.

## Solution 1: View vs Copy

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
view = arr[:]  # This is a view, not a copy!
view[0] = 99
print("Original after modifying view:", arr[0])  # Output: 99 (shared memory!)
# The original array is modified because view shares memory
```

## Solution 2: Broadcasting

```python
import numpy as np

a = np.array([[1, 2, 3]])  # shape (1, 3)
b = np.array([[10], [20]])  # shape (2, 1)
result = a + b  # Broadcasting to (2, 3)
print("Broadcasting result:\n", result)
# Expected output:
# [[11 12 13]
#  [21 22 23]]
```

## Solution 3: Memory Contiguity

```python
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
transposed = arr.T

print("Original C-contiguous:", arr.flags['C_CONTIGUOUS'])  # True
print("Original F-contiguous:", arr.flags['F_CONTIGUOUS'])  # False
print("Transposed C-contiguous:", transposed.flags['C_CONTIGUOUS'])  # False (usually)
print("Transposed F-contiguous:", transposed.flags['F_CONTIGUOUS'])  # True (usually)
```

---
*Each solution is a runnable script. Verify by running: `python -c "import numpy as np; <code>"`*