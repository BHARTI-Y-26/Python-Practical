# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 2
# Question Number: 2.3

import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculation History
history = []


# Scientific Calculator
def calculator():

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
        print("9. Cosine")
        print("10. Tangent")
        print("11. Show History")
        print("12. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 12:
                print("Calculator Closed Successfully!")
                break

            if choice == 11:
                print("\n===== CALCULATION HISTORY =====")

                if not history:
                    print("No calculations available.")
                else:
                    for item in history:
                        print(item)

                continue

            if choice < 1 or choice > 12:
                print("Invalid choice!")
                continue

            result = None

            if choice in [1, 2, 3, 4, 5]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = a + b

                elif choice == 2:
                    result = a - b

                elif choice == 3:
                    result = a * b

                elif choice == 4:
                    result = a / b

                elif choice == 5:
                    result = a ** b

            elif choice == 6:
                a = float(input("Enter number: "))

                if a < 0:
                    raise NegativeSqrtError(
                        "Square root of negative number is not allowed."
                    )

                result = math.sqrt(a)

            elif choice == 7:
                a = float(input("Enter number: "))

                if a <= 0:
                    raise ValueError(
                        "Logarithm requires a positive number."
                    )

                result = math.log(a)

            elif choice in [8, 9, 10]:
                angle = float(input("Enter angle in degrees: "))
                radians = math.radians(angle)

                if choice == 8:
                    result = math.sin(radians)

                elif choice == 9:
                    result = math.cos(radians)

                elif choice == 10:
                    if math.isclose(
                        math.cos(radians), 0, abs_tol=1e-12
                    ):
                        raise ValueError(
                            "Tangent is undefined for this angle."
                        )

                    result = math.tan(radians)

            # Store valid calculation
            history.append(
                f"Choice {choice}: Result = {result}"
            )

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

        except ValueError as e:
            print("Value Error:", e)

        except OverflowError:
            print("Error: Number is too large.")

        else:
            if result is not None:
                print("Result:", result)

        finally:
            print("Audit Status: Calculation attempt completed.")


calculator()