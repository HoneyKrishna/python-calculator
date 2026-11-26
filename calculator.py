"""
Simple Console Calculator
--------------------------
A beginner-friendly Python calculator supporting basic and
intermediate operations, with input validation and a running
history of calculations.

Run with: python calculator.py
"""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot perform modulus by zero.")
    return a % b


def square_root(a):
    if a < 0:
        raise ValueError("Cannot take square root of a negative number.")
    return math.sqrt(a)


OPERATIONS = {
    "1": ("Add (+)", add, 2),
    "2": ("Subtract (-)", subtract, 2),
    "3": ("Multiply (*)", multiply, 2),
    "4": ("Divide (/)", divide, 2),
    "5": ("Power (^)", power, 2),
    "6": ("Modulus (%)", modulus, 2),
    "7": ("Square Root (√)", square_root, 1),
}


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("  ⚠ That's not a valid number. Try again.")


def print_menu():
    print("\n===== PYTHON CALCULATOR =====")
    for key, (label, _, _) in OPERATIONS.items():
        print(f"  {key}. {label}")
    print("  H. Show history")
    print("  Q. Quit")
    print("==============================")


def main():
    history = []

    while True:
        print_menu()
        choice = input("Choose an option: ").strip().upper()

        if choice == "Q":
            print("Goodbye!")
            break

        if choice == "H":
            if not history:
                print("No calculations yet.")
            else:
                print("\n--- History ---")
                for line in history:
                    print(" ", line)
            continue

        if choice not in OPERATIONS:
            print("  ⚠ Invalid option. Please choose again.")
            continue

        label, func, arg_count = OPERATIONS[choice]

        try:
            if arg_count == 2:
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                result = func(a, b)
                record = f"{a} {label.split('(')[1][:-1]} {b} = {result}"
            else:
                a = get_number("Enter number: ")
                result = func(a)
                record = f"{label.split('(')[0].strip()}({a}) = {result}"

            print(f"  ✅ Result: {result}")
            history.append(record)

        except ZeroDivisionError as e:
            print(f"  ⚠ Error: {e}")
        except ValueError as e:
            print(f"  ⚠ Error: {e}")


if __name__ == "__main__":
    main()
