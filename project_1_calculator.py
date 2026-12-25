
"""
Smart Calculator - Python Project
Author: Revanth
Description: A feature-rich command-line calculator.
"""

import math
from datetime import datetime


# -------------------- CALCULATOR OPERATIONS --------------------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot calculate modulus with zero!")
    return a % b


def floor_division(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero!")
    return a // b


def square_root(a):
    if a < 0:
        raise ValueError("Square root of a negative number is not real!")
    return math.sqrt(a)


def percentage(a, b):
    return (a / 100) * b


# -------------------- INPUT VALIDATION --------------------

def get_number(message):
    while True:
        try:
            number = float(input(message))

            if not math.isfinite(number):
                print("Please enter a finite number!")
                continue

            return number

        except ValueError:
            print("Invalid input! Please enter a valid number.")


# -------------------- DISPLAY MENU --------------------

def display_menu():
    print("\n" + "=" * 45)
    print("          SMART PYTHON CALCULATOR")
    print("=" * 45)

    print(" 1.  Addition (+)")
    print(" 2.  Subtraction (-)")
    print(" 3.  Multiplication (*)")
    print(" 4.  Division (/)")
    print(" 5.  Power (**)")
    print(" 6.  Modulus (%)")
    print(" 7.  Floor Division (//)")
    print(" 8.  Square Root (sqrt)")
    print(" 9.  Percentage Calculator")
    print(" 10. View History")
    print(" 11. Clear History")
    print("  0. Exit")

    print("=" * 45)


# -------------------- CALCULATION HISTORY --------------------

def save_history(history, expression, result):
    timestamp = datetime.now().strftime("%H:%M:%S")

    history.append({
        "time": timestamp,
        "expression": expression,
        "result": result
    })


def view_history(history):
    print("\n---------- CALCULATION HISTORY ----------")

    if not history:
        print("No calculations performed yet.")
        return

    for index, item in enumerate(history, start=1):
        print(
            f"{index}. [{item['time']}] "
            f"{item['expression']} = {item['result']}"
        )


# -------------------- MAIN CALCULATOR --------------------

def calculator():
    history = []

    operations = {
        "1": ("Addition", add, "+"),
        "2": ("Subtraction", subtract, "-"),
        "3": ("Multiplication", multiply, "*"),
        "4": ("Division", divide, "/"),
        "5": ("Power", power, "**"),
        "6": ("Modulus", modulus, "%"),
        "7": ("Floor Division", floor_division, "//")
    }

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("\nThank you for using Smart Calculator!")
            print("Goodbye!")
            break

        elif choice == "10":
            view_history(history)
            continue

        elif choice == "11":
            history.clear()
            print("Calculation history cleared!")
            continue

        elif choice == "8":
            number = get_number("Enter a number: ")

            try:
                result = square_root(number)

                expression = f"sqrt({number})"

                print(f"\nResult: {result}")

                save_history(history, expression, result)

            except ValueError as error:
                print(f"Error: {error}")

            continue

        elif choice == "9":
            number = get_number("Enter the percentage: ")
            total = get_number("Enter the total value: ")

            result = percentage(number, total)

            expression = f"{number}% of {total}"

            print(f"\nResult: {result}")

            save_history(history, expression, result)

            continue

        elif choice in operations:
            name, operation, symbol = operations[choice]

            a = get_number("Enter first number: ")
            b = get_number("Enter second number: ")

            try:
                result = operation(a, b)

                expression = f"{a} {symbol} {b}"

                print(f"\n{name}: {expression}")
                print(f"Result: {result}")

                save_history(history, expression, result)

            except (ZeroDivisionError, OverflowError) as error:
                print(f"Error: {error}")

        else:
            print("Invalid choice! Please select from 0 to 11.")


# -------------------- PROGRAM ENTRY POINT --------------------

if __name__ == "__main__":
    calculator()
