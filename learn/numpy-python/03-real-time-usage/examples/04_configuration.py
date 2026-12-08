"""Example 4: Configuration and Secrets"""
import numpy as np
import os

# Read configuration from environment
ARRAY_DTYPE = os.getenv("ARRAY_DTYPE", "float64")
ARRAY_SHAPE = os.getenv("ARRAY_SHAPE", "100, 100")

dtype = getattr(np, ARRAY_DTYPE) if ARRAY_DTYPE else np.float64
shape = tuple(int(x.strip()) for x in ARRAY_SHAPE.split(",")) if ARRAY_SHAPE else (100, 100)

arr = np.zeros(shape, dtype=dtype)
print(f"Created array with dtype={dtype}, shape={shape}")

# Example with validation
def create_array_from_config(dtype_name, shape_str):
    """Create array from config with validation."""
    try:
        dtype = getattr(np, dtype_name)
    except AttributeError:
        logging.warning(f"Unknown dtype: {dtype_name}, using float64")
        dtype = np.float64

    shape = tuple(int(x.strip()) for x in shape_str.split(",")) if shape_str else (100, 100)

    # Validate shape
    if any(s <= 0 for s in shape):
        raise ValueError("All shape dimensions must be positive")

    arr = np.zeros(shape, dtype=dtype)
    return arr


# Use the configured array
if __name__ == "__main__":
    arr = create_array_from_config(ARRAY_DTYPE, ARRAY_SHAPE)
    print(f"Array created successfully: shape={arr.shape}, dtype={arr.dtype}")

    # Set environment variables before running:
    # export ARRAY_DTYPE="float32"
    # export ARRAY_SHAPE="50, 50"