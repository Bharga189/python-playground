# Exercises: NumPy Internals and Performance

Attempt these exercises before checking the solutions.

## Exercise 1: View vs Copy
Create a 1D array, make a view of it, and modify the view. Verify that the original array is also modified.

```python
import numpy as np
# Your code here
```

## Exercise 2: Broadcasting
Given `a = np.array([[1, 2, 3]])` with shape (1, 3) and `b = np.array([[10], [20]])` with shape (2, 1), use broadcasting to create a (2, 3) result.

```python
import numpy as np
a = np.array([[1, 2, 3]])
b = np.array([[10], [20]])
# Your code here
# Expected: [[11, 12, 13], [21, 22, 23]]
```

## Exercise 3: Memory Contiguity
Create a 3x3 array, transpose it, and check whether the transposed array is C-contiguous and/or F-contiguous.

```python
import numpy as np
# Your code here
```

---
*Write your solutions in the solutions folder and verify each one runs correctly.*