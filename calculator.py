"""Arithmetic operations module for the Interactive Calculator & Unit Converter.

Provides basic mathematical functions (addition, subtraction, multiplication,
and division) along with a lookup dictionary mapping menu choices to operations.
"""

from typing import Callable


def add(first_number: float, second_number: float) -> float:
    """Return the sum of two numbers."""
    return first_number + second_number


def subtract(first_number: float, second_number: float) -> float:
    """Return the difference of two numbers (first_number - second_number)."""
    return first_number - second_number


def multiply(first_number: float, second_number: float) -> float:
    """Return the product of two numbers."""
    return first_number * second_number


def divide(first_number: float, second_number: float) -> float:
    """Return the quotient of two numbers (first_number / second_number).

    Raises:
        ZeroDivisionError: If second_number is zero.
    """
    # Guard against division by zero before performing the calculation.
    if second_number == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return first_number / second_number


# Dictionary mapping menu options to their display name, symbol, and function.
OPERATIONS: dict[str, dict[str, str | Callable[[float, float], float]]] = {
    "1": {
        "name": "Addition",
        "symbol": "+",
        "func": add,
    },
    "2": {
        "name": "Subtraction",
        "symbol": "-",
        "func": subtract,
    },
    "3": {
        "name": "Multiplication",
        "symbol": "*",
        "func": multiply,
    },
    "4": {
        "name": "Division",
        "symbol": "/",
        "func": divide,
    },
}

