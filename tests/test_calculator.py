"""
Tests for the calculator module.

These tests verify the basic arithmetic operations.
"""

import pytest
from src.calculator import add, subtract, multiply, divide


def test_add_positive_numbers():
    """Test adding two positive numbers."""
    assert add(5, 3) == 8


def test_add_negative_numbers():
    """Test adding two negative numbers."""
    assert add(-2, -3) == -5


def test_subtract_positive():
    """Test subtracting positive numbers."""
    assert subtract(10, 4) == 6


def test_subtract_negative():
    """Test subtracting with negative numbers."""
    assert subtract(5, -3) == 8


def test_multiply_positive():
    """Test multiplying positive numbers."""
    assert multiply(4, 5) == 20


def test_multiply_by_zero():
    """Test multiplying by zero."""
    assert multiply(10, 0) == 0


def test_divide_positive():
    """Test dividing positive numbers."""
    assert divide(20, 4) == 5.0


def test_divide_by_zero():
    """Test that dividing by zero raises ValueError."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
