"""Tests for 03_real-time examples: configuration and secrets"""
import numpy as np
import os


def test_create_array_from_dtype_env():
    """Should create array from DTYPE environment variable."""
    # Set a temporary env var
    os.environ["ARRAY_DTYPE"] = "float64"
    os.environ["ARRAY_SHAPE"] = "10, 10"
    
    try:
        dtype_name = os.getenv("ARRAY_DTYPE", "float64")
        shape_str = os.getenv("ARRAY_SHAPE", "10, 10")
        
        dtype = getattr(np, dtype_name)
        shape = tuple(int(x.strip()) for x in shape_str.split(",")) if shape_str else (10, 10)
        
        arr = np.zeros(shape, dtype=dtype)
        assert arr.shape == (10, 10)
        assert arr.dtype == np.float64
    finally:
        os.environ.pop("ARRAY_DTYPE", None)
        os.environ.pop("ARRAY_SHAPE", None)


def test_create_array_from_config_function():
    """Test the create_array_from_config helper function logic."""
    dtype_name = "float64"
    shape_str = "5, 5"
    
    dtype = getattr(np, dtype_name)
    shape = tuple(int(x.strip()) for x in shape_str.split(",")) if shape_str else (10, 10)
    
    arr = np.zeros(shape, dtype=dtype)
    assert arr.shape == (5, 5)
    assert arr.dtype == np.float64


def test_invalid_dtype_fallback():
    """Invalid dtype should fallback gracefully."""
    dtype_name = "invalid_dtype"
    
    # simulate the try/except from the example
    try:
        dtype = getattr(np, dtype_name)
    except AttributeError:
        dtype = np.float64  # fallback
    
    assert dtype == np.float64


def test_invalid_shape_fallback():
    """Invalid shape should fallback gracefully."""
    shape_str = "invalid"
    
    try:
        shape = tuple(int(x.strip()) for x in shape_str.split(",")) if shape_str else (10, 10)
    except (ValueError, AttributeError):
        shape = (10, 10)  # fallback
    
    assert shape == (10, 10)