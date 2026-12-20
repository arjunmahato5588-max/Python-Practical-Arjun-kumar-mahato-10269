# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide")
    print("5.Power 6.Square root 7.Log 8.Sin (degrees)")
    print("9.Show history 10.Exit")
    choice = input("Enter choice: ")

    if choice == "10":
        break
    if choice == "9":
        print("History:", history)
        continue

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
            elif choice == "2":
                result = a - b
            elif choice == "3":
                result = a * b
            elif choice == "4":
                result = a / b
            else:
                result = math.pow(a, b)

        elif choice in ["6", "7", "8"]:
            a = float(input("Enter number: "))
            if choice == "6":
                if a < 0:
                    raise NegativeSqrtError("Square root of a negative number is not allowed.")
                result = math.sqrt(a)
            elif choice == "7":
                result = math.log(a)
            else:
                result = math.sin(math.radians(a))
        else:
            print("Invalid choice.")
            continue

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Error:", error)
    except ValueError:
        print("Error: Invalid input or math domain.")
    else:
        print("Result:", result)
        history.append((choice, result))
    finally:
        print("Audit: Calculation attempt completed.")

print("Final valid calculation history:", history)
