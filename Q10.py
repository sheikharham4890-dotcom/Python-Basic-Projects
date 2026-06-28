import math
import random
from datetime import datetime

history = {}

def arithmetic():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Enter operation (+, -, *, /): ")

        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            return a / b
        else:
            print("Invalid operator.")
            return None
    except ValueError:
        print("Invalid input.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    return None

def scientific():
    try:
        print("1. Square Root")
        print("2. Factorial")
        print("3. Power")
        ch = int(input("Enter choice: "))

        if ch == 1:
            n = float(input("Enter number: "))
            return math.sqrt(n)
        elif ch == 2:
            n = int(input("Enter number: "))
            return math.factorial(n)
        elif ch == 3:
            a = float(input("Enter base: "))
            b = float(input("Enter exponent: "))
            return math.pow(a, b)
        else:
            print("Invalid choice.")
            return None
    except Exception as e:
        print("Error:", e)
    return None

while True:
    print("\n--- Smart Calculator & Data Manager ---")
    print("1. Basic Arithmetic")
    print("2. Scientific Calculations")
    print("3. Generate Random Numbers")
    print("4. Store Result")
    print("5. View History")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        result = arithmetic()
        if result is not None:
            print("Result:", result)

    elif choice == "2":
        result = scientific()
        if result is not None:
            print("Result:", result)

    elif choice == "3":
        try:
            start = int(input("Enter start: "))
            end = int(input("Enter end: "))
            result = random.randint(start, end)
            print("Random Number:", result)
        except ValueError:
            print("Invalid input.")

    elif choice == "4":
        if "result" in locals():
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            history[timestamp] = result
            print("Result stored successfully.")
        else:
            print("No result available to store.")

    elif choice == "5":
        if history:
            print("\nHistory:")
            for time, value in history.items():
                print(time, ":", value)
        else:
            print("No history available.")

    elif choice == "6":
        print("Thank you for using the Smart Calculator & Data Manager!")
        break

    else:
        print("Invalid choice.")