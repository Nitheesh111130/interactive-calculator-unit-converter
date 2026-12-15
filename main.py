"""Interactive Calculator & Unit Converter CLI application.

Provides a menu-driven command-line interface for performing basic
arithmetic operations and common unit conversions with input validation.
"""

import math

from calculator import OPERATIONS
from converter import CONVERSIONS

# Top-level menu choices mapped to their descripti1ons.
MAIN_MENU_OPTIONS: dict[str, str] = {
    "1": "Calculator (Add, Subtract, Multiply, Divide)",
    "2": "Unit Converter (KM->Miles, Celsius->Fahrenheit, KG->Pounds)",
    "3": "Exit",
}


def format_number(value: float) -> str:
    """Format a number cleanly without unnecessary trailing zeros."""
    if value == 0:
        return "0"
    if value.is_integer() and abs(value) < 1e15:
        return str(int(value))

    if 1e-6 <= abs(value) < 1e12:
        return f"{value:.6f}".rstrip("0").rstrip(".")
    return f"{value:.6g}"


def get_valid_number(prompt: str) -> float:
    """Prompt the user until they enter a valid finite number."""
    while True:
        raw_input = input(prompt).strip()
        if not raw_input:
            print("Invalid input: value cannot be empty. Please enter a number.")
            continue

        try:
            number = float(raw_input)
        except ValueError:
            print(f"Invalid input: '{raw_input}' is not a valid number.")
            continue

        # Reject special float values such as 'nan' or 'inf'.
        if not math.isfinite(number):
            print("Invalid input: please enter a finite number.")
            continue

        return number


def get_menu_choice(prompt: str, valid_options: dict[str, object], allow_back: bool = False) -> str:
    """Prompt the user until they choose a valid option from valid_options."""
    while True:
        choice = input(prompt).strip()
        if allow_back and choice == "0":
            return choice
        if choice in valid_options:
            return choice
        print("Invalid selection. Please choose one of the listed option numbers.")


def display_main_menu() -> None:
    """Print the main application menu."""
    print("\n=== Interactive Calculator & Unit Converter ===")
    for key, label in MAIN_MENU_OPTIONS.items():
        print(f"  {key}. {label}")


def run_calculator() -> None:
    """Display the calculator submenu, collect inputs, and show the result."""
    while True:
        print("\n--- Calculator ---")
        for key, details in OPERATIONS.items():
            print(f"  {key}. {details['name']} ({details['symbol']})")
        print("  0. Back to Main Menu")

        choice = get_menu_choice(
            "Select an operation (0-4): ",
            OPERATIONS,
            allow_back=True,
        )
        if choice == "0":
            return

        operation = OPERATIONS[choice]
        first_number = get_valid_number("Enter the first number: ")
        second_number = get_valid_number("Enter the second number: ")

        try:
            result = operation["func"](first_number, second_number)
        except ZeroDivisionError as error:
            print(f"Error: {error}")
            continue

        print(
            f"Result: {format_number(first_number)} {operation['symbol']} "
            f"{format_number(second_number)} = {format_number(result)}"
        )


def run_converter() -> None:
    """Display the unit converter submenu, collect input, and show the result."""
    while True:
        print("\n--- Unit Converter ---")
        for key, details in CONVERSIONS.items():
            print(f"  {key}. {details['name']}")
        print("  0. Back to Main Menu")

        choice = get_menu_choice(
            "Select a conversion (0-3): ",
            CONVERSIONS,
            allow_back=True,
        )
        if choice == "0":
            return

        conversion = CONVERSIONS[choice]
        value = get_valid_number(
            f"Enter value in {conversion['input_unit']}: "
        )

        try:
            converted_value = conversion["func"](value)
        except ValueError as error:
            print(f"Error: {error}")
            continue

        print(
            f"Result: {format_number(value)} {conversion['input_unit']} = "
            f"{format_number(converted_value)} {conversion['output_unit']}"
        )


def main() -> None:
    """Run the main interactive application loop."""
    try:
        while True:
            display_main_menu()
            choice = get_menu_choice("Select an option (1-3): ", MAIN_MENU_OPTIONS)

            if choice == "1":
                run_calculator()
            elif choice == "2":
                run_converter()
            elif choice == "3":
                print("Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nExiting application. Goodbye!")


if __name__ == "__main__":
    main()

