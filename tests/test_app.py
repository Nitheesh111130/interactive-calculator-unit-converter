"""Unit tests for the Interactive Calculator & Unit Converter."""

import io
import unittest
from unittest.mock import patch

import calculator
import converter
import main


class TestCalculator(unittest.TestCase):
    """Tests for arithmetic operations in calculator.py."""

    def test_add(self) -> None:
        self.assertEqual(calculator.add(10, 5), 15)
        self.assertEqual(calculator.add(-3, 7), 4)
        self.assertAlmostEqual(calculator.add(1.5, 2.25), 3.75)

    def test_subtract(self) -> None:
        self.assertEqual(calculator.subtract(10, 5), 5)
        self.assertEqual(calculator.subtract(3, 8), -5)
        self.assertAlmostEqual(calculator.subtract(5.5, 2.2), 3.3)

    def test_multiply(self) -> None:
        self.assertEqual(calculator.multiply(6, 7), 42)
        self.assertEqual(calculator.multiply(-4, 5), -20)
        self.assertEqual(calculator.multiply(123, 0), 0)

    def test_divide(self) -> None:
        self.assertEqual(calculator.divide(20, 4), 5)
        self.assertAlmostEqual(calculator.divide(7, 2), 3.5)
        self.assertEqual(calculator.divide(-9, 3), -3)

    def test_divide_by_zero_raises_error(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(10, 0)
        with self.assertRaises(ZeroDivisionError):
            calculator.divide(0, 0.0)

    def test_operations_dictionary(self) -> None:
        self.assertEqual(set(calculator.OPERATIONS.keys()), {"1", "2", "3", "4"})
        self.assertIs(calculator.OPERATIONS["1"]["func"], calculator.add)
        self.assertIs(calculator.OPERATIONS["2"]["func"], calculator.subtract)
        self.assertIs(calculator.OPERATIONS["3"]["func"], calculator.multiply)
        self.assertIs(calculator.OPERATIONS["4"]["func"], calculator.divide)


class TestConverter(unittest.TestCase):
    """Tests for unit conversions in converter.py."""

    def test_km_to_miles(self) -> None:
        self.assertEqual(converter.km_to_miles(0), 0)
        self.assertAlmostEqual(converter.km_to_miles(10), 6.21371)

    def test_km_to_miles_negative_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            converter.km_to_miles(-5)

    def test_celsius_to_fahrenheit(self) -> None:
        self.assertEqual(converter.celsius_to_fahrenheit(0), 32)
        self.assertEqual(converter.celsius_to_fahrenheit(100), 212)
        self.assertEqual(converter.celsius_to_fahrenheit(-40), -40)

    def test_kg_to_pounds(self) -> None:
        self.assertEqual(converter.kg_to_pounds(0), 0)
        self.assertAlmostEqual(converter.kg_to_pounds(10), 22.0462)

    def test_kg_to_pounds_negative_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            converter.kg_to_pounds(-1.5)

    def test_conversions_dictionary(self) -> None:
        self.assertEqual(set(converter.CONVERSIONS.keys()), {"1", "2", "3"})
        self.assertIs(converter.CONVERSIONS["1"]["func"], converter.km_to_miles)
        self.assertIs(
            converter.CONVERSIONS["2"]["func"], converter.celsius_to_fahrenheit
        )
        self.assertIs(converter.CONVERSIONS["3"]["func"], converter.kg_to_pounds)


class TestCLIValidationAndFlows(unittest.TestCase):
    """Tests for CLI input validation, error handling, and menu flows."""

    def test_format_number(self) -> None:
        self.assertEqual(main.format_number(-0.0), "0")
        self.assertEqual(main.format_number(10.0), "10")
        self.assertEqual(main.format_number(6.21371), "6.21371")
        self.assertEqual(main.format_number(1e-8), "1e-08")

    def test_get_valid_number_rejects_invalid_then_accepts_valid(self) -> None:
        user_inputs = ["", "abc", "nan", "inf", "42.5"]
        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as fake_out:
                result = main.get_valid_number("Enter number: ")

        self.assertEqual(result, 42.5)
        output = fake_out.getvalue()
        self.assertIn("cannot be empty", output)
        self.assertIn("not a valid number", output)
        self.assertIn("finite number", output)

    def test_get_menu_choice_rejects_invalid_then_accepts_valid(self) -> None:
        with patch("builtins.input", side_effect=["9", "x", "2"]):
            with patch("sys.stdout", new_callable=io.StringIO) as fake_out:
                choice = main.get_menu_choice("Choice: ", main.MAIN_MENU_OPTIONS)

        self.assertEqual(choice, "2")
        self.assertIn("Invalid selection", fake_out.getvalue())

    def test_calculator_flow_with_division_by_zero_and_valid_operation(self) -> None:
        # Select division (4), divide 10 by 0 (error), then addition (1) 12 + 8, then back (0), then exit (3)
        user_inputs = ["1", "4", "10", "0", "1", "12", "8", "0", "3"]
        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as fake_out:
                main.main()

        output = fake_out.getvalue()
        self.assertIn("Error: Cannot divide by zero.", output)
        self.assertIn("Result: 12 + 8 = 20", output)
        self.assertIn("Goodbye!", output)

    def test_converter_flow_with_negative_input_and_valid_conversion(self) -> None:
        # Select converter (2), KM->Miles (1) with -5 (error), Celsius->F (2) with 25, back (0), exit (3)
        user_inputs = ["2", "1", "-5", "2", "25", "0", "3"]
        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=io.StringIO) as fake_out:
                main.main()

        output = fake_out.getvalue()
        self.assertIn("Error: Distance in kilometers cannot be negative.", output)
        self.assertIn("Result: 25 °C = 77 °F", output)
        self.assertIn("Goodbye!", output)


if __name__ == "__main__":
    unittest.main()

