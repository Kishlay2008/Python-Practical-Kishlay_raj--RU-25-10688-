# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 2, Q : 2.3

import math

history = []

# Custom Exception
class NegativeRootError(Exception):
    pass


# Calculator Functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    if a < 0:
        raise NegativeRootError("Negative square root not allowed!")
    return math.sqrt(a)

def logarithm(a):
    if a <= 0:
        raise ValueError("Log requires a positive number!")
    return math.log(a)

def trigonometry(a):
    return math.sin(math.radians(a))


# Main Menu
while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. History")
    print("10. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 10:
            break

        if choice == 9:
            print("Calculation History:", history)
            continue

        if choice not in range(1, 9):
            raise ValueError("Invalid menu choice!")

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = add(a, b)
            elif choice == 2:
                result = subtract(a, b)
            elif choice == 3:
                result = multiply(a, b)
            elif choice == 4:
                result = divide(a, b)
            else:
                result = power(a, b)

        else:
            a = float(input("Enter number: "))

            if choice == 6:
                result = square_root(a)
            elif choice == 7:
                result = logarithm(a)
            else:
                result = trigonometry(a)

        if not math.isfinite(result):
            raise OverflowError("Result is too large!")

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")

    except OverflowError:
        print("Error: Calculation overflow!")

    except NegativeRootError as e:
        print("Custom Error:", e)

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Audit Status: Calculation attempt completed!")

print("\nFinal History:", history)
print("Calculator Closed!")
