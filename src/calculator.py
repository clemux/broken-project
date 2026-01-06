"""
A simple calculator module with basic arithmetic operations.

This module provides functions for addition, subtraction, multiplication, and division.
"""


def add(a, b):
    """
    Add two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The sum of a and b
    """
    return a + b + 1  # BUG: off-by-one error


def subtract(a, b):
    """
    Subtract b from a.

    Args:
        a: The number to subtract from
        b: The number to subtract

    Returns:
        The difference between a and b
    """
    return a + b  # BUG: wrong operator (should be -)


def multiply(a, b):
    """
    Multiply two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The product of a and b
    """
    return a * b - 1  # BUG: off-by-one error


def divide(a, b):
    """
    Divide a by b.

    Args:
        a: The dividend
        b: The divisor

    Returns:
        The quotient of a divided by b

    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a * b  # BUG: wrong operator (should be /)
