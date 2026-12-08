"""Tests for 02_advanced examples: views vs copies and memory layout"""
import numpy as np


def test_view_shares_memory():
    """Modifying a view should modify the original."""
    arr = np.array([1, 2, 3, 4, 5])
    view = arr[:]
    view[0] = 99
    assert arr[0] == 99, "View should share memory with original"


def test_copy_is_independent():
    """Modifying a copy should NOT modify the original."""
    arr = np.array([1, 2, 3, 4, 5])
    copy = arr.copy()
    copy[0] = 88
    assert arr[0] == 1, "Copy should be independent of original"


def test_fortran_contiguous():
    """Create and check Fortran-order array."""
    arr_f = np.array([[1, 2, 3], [4, 5, 6]], order='F')
    assert arr_f.flags['F_CONTIGUOUS'] == True


def test_c_contiguous_default():
    """Default arrays are C-contiguous."""
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    assert arr.flags['C_CONTIGUOUS'] == True


def test_broadcasting_shapes():
    """Test broadcasting (1,3) + (2,1) -> (2,3)."""
    a = np.array([[1, 2, 3]])  # shape (1, 3)
    b = np.array([[10], [20]])  # shape (2, 1)
    result = a + b
    expected = np.array([[11, 12, 13], [21, 22, 23]])
    assert np.array_equal(result, expected)


def test_broadcasting_1d_and_2d():
    """Test broadcasting 1D + 2D."""
    c = np.array([1, 2, 3])  # shape (3,)
    d = np.array([[10], [20]])  # shape (2, 1)
    result = c + d
    expected = np.array([[11, 12, 13], [21, 22, 23]])
    assert np.array_equal(result, expected)


def test_broadcasting_with_scalar():
    """Test broadcasting scalar to array."""
    e = np.array([1, 2, 3])
    result = e + 10
    assert np.array_equal(result, np.array([11, 12, 13]))