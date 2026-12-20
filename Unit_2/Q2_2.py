# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 2
# Question: 2.2

operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]
    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + sequence[-2])
    return sequence

def list_sum(values):
    if not values:
        return 0
    return values[0] + list_sum(values[1:])

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello", name)

def show_details(name, course="Python"):
    print("Name:", name, "| Course:", course)

while True:
    print("\n1. Factorial  2. Fibonacci  3. Recursive sum")
    print("4. Function arguments  5. Data pipeline  6. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter a non-negative number: "))
        if n < 0:
            print("Enter a valid number.")
        else:
            print("Factorial:", factorial(n))
        operations += 1

    elif choice == "2":
        n = int(input("How many terms? "))
        print("Fibonacci:", fibonacci(n))
        operations += 1

    elif choice == "3":
        values = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Sum:", list_sum(values))
        operations += 1

    elif choice == "4":
        name = input("Enter name: ")
        greet(name)
        show_details(course="Python", name=name)
        print("Operations executed:", operations)

    elif choice == "5":
        values = list(map(int, input("Enter numbers: ").split()))
        clean = list(filter(lambda x: x >= 0, values))
        evens = list(filter(lambda x: x % 2 == 0, clean))
        squared = list(map(lambda x: x ** 2, evens))
        discounted = list(map(lambda x: round(x * 0.90, 2), squared))
        print("Non-negative:", clean)
        print("Even values:", evens)
        print("Squared values:", squared)
        print("After 10% discount:", discounted)
        operations += 1

    elif choice == "6":
        print("Total operations:", operations)
        break

    else:
        print("Invalid choice. Try again.")
