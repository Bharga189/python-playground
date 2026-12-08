"""Tests for 01_basic examples: creating arrays"""
import numpy as np


def test_1d_array():
    arr = np.array([1, 2, 3, 4, 5])
    assert arr.shape == (5,)
    assert arr.dtype == np.int64
    assert np.array_equal(arr, np.array([1, 2, 3, 4, 5]))


def test_2d_array():
    matrix = np.array([[1, 2, 3], [4, 5, 6]])
    assert matrix.shape == (2, 3)
    assert matrix.shape[1] == 3


def test_element_wise_addition():
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    result = a + b
    assert np.array_equal(result, np.array([5, 7, 9]))


if __name__ == "__main__":
    test_1d_array()
    test_2d_array()
    test_element_wise_addition()
    print("All tests passed!")