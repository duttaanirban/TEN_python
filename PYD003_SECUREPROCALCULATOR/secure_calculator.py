"""
Secure Calculator Pro
Author: Your Name
Roll No: Your Roll Number

Concepts Used:
✔ OOP
✔ Exception Handling
✔ Custom Exceptions
✔ File Handling
✔ Logging
✔ Input Validation
✔ Menu Driven Programming
"""

import logging
from datetime import datetime
from collections import Counter

# ----------------------------
# Logging Configuration
# ----------------------------
logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ----------------------------
# Custom Exceptions
# ----------------------------
class InvalidNumberError(Exception):
    """Raised when user enters invalid number"""
    pass


class DivisionByZeroError(Exception):
    """Raised when denominator is zero"""
    pass


# ----------------------------
# Calculator Class
# ----------------------------
class Calculator:

    HISTORY_FILE = "history.txt"

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise DivisionByZeroError("Division by zero is not allowed.")
        return a / b

    def save_history(self, expression):
        with open(self.HISTORY_FILE, "a") as file:
            file.write(expression + "\n")

    def view_history(self):
        try:
            with open(self.HISTORY_FILE, "r") as file:
                data = file.read()

                if data.strip():
                    print("\n===== Calculation History =====")
                    print(data)
                else:
                    print("No calculations found.")

        except FileNotFoundError:
            print("History file not found.")


# ----------------------------
# Analytics Class
# ----------------------------
class Analytics:

    @staticmethod
    def total_calculations():
        try:
            with open("history.txt", "r") as file:
                return len(file.readlines())
        except FileNotFoundError:
            return 0

    @staticmethod
    def total_errors():
        try:
            with open("error.log", "r") as file:
                return len(file.readlines())
        except FileNotFoundError:
            return 0

    @staticmethod
    def most_common_error():

        try:
            with open("error.log", "r") as file:
                lines = file.readlines()

            if not lines:
                return "No Errors"

            error_types = []

            for line in lines:
                if "DivisionByZeroError" in line:
                    error_types.append("DivisionByZeroError")
                elif "InvalidNumberError" in line:
                    error_types.append("InvalidNumberError")
                else:
                    error_types.append("Other Error")

            return Counter(error_types).most_common(1)[0][0]

        except FileNotFoundError:
            return "No Errors"

    @staticmethod
    def generate_report():

        print("\n========== ANALYTICS REPORT ==========")
        print("Total Calculations :", Analytics.total_calculations())
        print("Total Errors       :", Analytics.total_errors())
        print("Most Common Error  :", Analytics.most_common_error())
        print("======================================\n")


# ----------------------------
# Secure Calculator App
# ----------------------------
class SecureCalculatorApp:

    def __init__(self):
        self.calculator = Calculator()

    def get_number(self, message):

        value = input(message)

        try:
            return float(value)

        except ValueError:
            raise InvalidNumberError(
                f"Invalid numeric value entered: {value}"
            )

    def perform_calculation(self):

        try:

            print("\nOperations")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")

            choice = input("Enter choice (1-4): ")

            if choice not in ['1', '2', '3', '4']:
                raise ValueError("Invalid operation selected.")

            num1 = self.get_number("Enter First Number: ")
            num2 = self.get_number("Enter Second Number: ")

            if choice == '1':
                result = self.calculator.add(num1, num2)
                operator = "+"

            elif choice == '2':
                result = self.calculator.subtract(num1, num2)
                operator = "-"

            elif choice == '3':
                result = self.calculator.multiply(num1, num2)
                operator = "*"

            else:
                result = self.calculator.divide(num1, num2)
                operator = "/"

        except InvalidNumberError as e:

            logging.error(f"InvalidNumberError: {e}")
            print("Error:", e)

        except DivisionByZeroError as e:

            logging.error(f"DivisionByZeroError: {e}")
            print("Error:", e)

        except Exception as e:

            logging.error(f"{type(e).__name__}: {e}")
            print("Unexpected Error:", e)

        else:

            expression = f"{num1} {operator} {num2} = {result}"

            print("\nResult:", result)

            self.calculator.save_history(expression)

        finally:
            print("Operation Completed.\n")

    def view_error_report(self):

        try:
            with open("error.log", "r") as file:

                data = file.read()

                print("\n===== Error Report =====")

                if data.strip():
                    print(data)
                else:
                    print("No errors logged.")

        except FileNotFoundError:
            print("No error log file found.")

    def run(self):

        while True:

            print("\n========== Secure Calculator Pro ==========")
            print("1. Perform Calculation")
            print("2. View Calculation History")
            print("3. View Error Report")
            print("4. Generate Analytics Report")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.perform_calculation()

            elif choice == "2":
                self.calculator.view_history()

            elif choice == "3":
                self.view_error_report()

            elif choice == "4":
                Analytics.generate_report()

            elif choice == "5":
                print("\nThank you for using Secure Calculator Pro!")
                break

            else:
                print("Invalid Menu Choice.")


# ----------------------------
# Main Program
# ----------------------------
if __name__ == "__main__":
    app = SecureCalculatorApp()
    app.run()