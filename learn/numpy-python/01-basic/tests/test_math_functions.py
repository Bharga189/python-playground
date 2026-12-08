"""Tests for 01_basic examples: mathematical functions"""
import numpy as np


def test_square():
    arr = np.array([1, 4, 9, 16, 25])
    result = np.square(arr)
    assert np.array_equal(result, np.array([1, 16, 81, 256, 625]))


def test_square_root():
    arr = np.array([1, 4, 9, 16, 25])
    result = np.sqrt(arr)
    assert np.array_equal(result, np.array([1., 2., 3., 4., 5.]))


def test_mean():
    arr = np.array([1, 2, 3, 4, 5])
    result = np.mean(arr)
    assert result == 3.0


def test_median():
    arr = np.array([1, 2, 3, 4, 5])
    result = np.median(arr)
    assert result == 3.0


def test_dot_product():
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    result = np.dot(a, b)
    assert result == 32  # 1*4 + 2*5 + 3*6