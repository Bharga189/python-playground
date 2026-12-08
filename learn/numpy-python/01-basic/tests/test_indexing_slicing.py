"""Tests for 01_basic examples: indexing and slicing"""
import numpy as np


def test_basic_indexing():
    arr = np.array([10, 20, 30, 40, 50])
    assert arr[0] == 10
    assert arr[-1] == 50


def test_slicing():
    arr = np.array([10, 20, 30, 40, 50])
    assert np.array_equal(arr[:3], np.array([10, 20, 30]))
    assert np.array_equal(arr[-3:], np.array([30, 40, 50]))
    assert np.array_equal(arr[1:4], np.array([20, 30, 40]))


def test_2d_indexing():
    matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert matrix[0, 1] == 2
    assert matrix[1, 0] == 4
    assert np.array_equal(matrix[0, :], np.array([1, 2, 3]))
    assert np.array_equal(matrix[:, 0], np.array([1, 4, 7]))


if __name__ == "__main__":
    test_basic_indexing()
    test_slicing()
    test_2d_indexing()
    print("All tests passed!")