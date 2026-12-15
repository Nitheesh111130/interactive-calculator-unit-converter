# Interactive Calculator & Unit Converter

A clean, modular, menu-driven Python command-line application for performing basic arithmetic calculations and common unit conversions with full input validation and error handling.

## Features

- **Arithmetic Calculator**
  - Addition (`+`)
  - Subtraction (`-`)
  - Multiplication (`*`)
  - Division (`/`) with division-by-zero protection
- **Unit Converter**
  - Kilometers to Miles (`km` → `miles`)
  - Celsius to Fahrenheit (`°C` → `°F`)
  - Kilograms to Pounds (`kg` → `lbs`)
- **Input Validation & Error Handling**
  - Rejects empty strings, non-numeric text, `NaN`, and infinity (`inf`)
  - Validates menu selections and allows returning to the main menu
  - Prevents negative values for distance (km) and weight (kg) conversions
  - Handles `Ctrl+C` (`KeyboardInterrupt`) and `EOFError` gracefully

## Project Structure

```text
Project 1/
├── calculator.py       # Arithmetic functions and OPERATIONS lookup dictionary
├── converter.py        # Unit conversion functions and CONVERSIONS lookup dictionary
├── main.py             # Entry point, menu loops, and input validation
├── tests/
│   ├── __init__.py
│   └── test_app.py     # Automated unit tests for all operations and invalid inputs
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or higher (uses standard library only; no external packages required)

## How to Run

1. Open a terminal in the project root directory.
2. Run the application:

```bash
python main.py
```

### Running in VS Code

1. Open the `Project 1` folder in VS Code (`File` → `Open Folder...`).
2. Open `main.py`.
3. Click the **Run Python File** (▶) button in the top-right corner, or open the integrated terminal (`Ctrl + ~`) and run:

```bash
python main.py
```

## Example Usage

```text
=== Interactive Calculator & Unit Converter ===
  1. Calculator (Add, Subtract, Multiply, Divide)
  2. Unit Converter (KM->Miles, Celsius->Fahrenheit, KG->Pounds)
  3. Exit
Select an option (1-3): 1

--- Calculator ---
  1. Addition (+)
  2. Subtraction (-)
  3. Multiplication (*)
  4. Division (/)
  0. Back to Main Menu
Select an operation (0-4): 4
Enter the first number: 10
Enter the second number: 0
Error: Cannot divide by zero.
```

## Running Tests

Run the full test suite using Python's built-in `unittest` module:

```bash
python -m unittest discover -s tests -v
```

