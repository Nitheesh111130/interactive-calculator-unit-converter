"""Unit conversion module for the Interactive Calculator & Unit Converter.

Supports conversions for distance (km to miles), temperature (Celsius to
Fahrenheit), and weight (kg to pounds), organized via a conversion dictionary.
"""

from typing import Callable

# Standard conversion constants
KM_TO_MILES_FACTOR = 0.621371
KG_TO_POUNDS_FACTOR = 2.20462


def km_to_miles(kilometers: float) -> float:
    """Convert distance from kilometers to miles.

    Raises:
        ValueError: If kilometers is negative.
    """
    if kilometers < 0:
        raise ValueError("Distance in kilometers cannot be negative.")
    return kilometers * KM_TO_MILES_FACTOR


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert temperature from degrees Celsius to degrees Fahrenheit."""
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kilograms: float) -> float:
    """Convert weight from kilograms to pounds.

    Raises:
        ValueError: If kilograms is negative.
    """
    if kilograms < 0:
        raise ValueError("Weight in kilograms cannot be negative.")
    return kilograms * KG_TO_POUNDS_FACTOR


# Dictionary mapping menu options to conversion metadata and functions.
CONVERSIONS: dict[str, dict[str, str | Callable[[float], float]]] = {
    "1": {
        "name": "Kilometers to Miles",
        "input_unit": "km",
        "output_unit": "miles",
        "func": km_to_miles,
    },
    "2": {
        "name": "Celsius to Fahrenheit",
        "input_unit": "°C",
        "output_unit": "°F",
        "func": celsius_to_fahrenheit,
    },
    "3": {
        "name": "Kilograms to Pounds",
        "input_unit": "kg",
        "output_unit": "lbs",
        "func": kg_to_pounds,
    },
}

