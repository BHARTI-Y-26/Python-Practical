
# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 2
# Question Number: 2.2

operations_count = 0


# Recursive Fibonacci Function
def fibonacci(n):
    global operations_count
    operations_count += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial Function
def factorial(n):
    global operations_count
    operations_count += 1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(numbers):
    global operations_count
    operations_count += 1

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, key, low=0, high=None):
    global operations_count
    operations_count += 1

    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# Default and Keyword Arguments
def student_details(name, course="Python"):
    global operations_count
    operations_count += 1

    print("Name:", name)
    print("Course:", course)


# Local and Global Scope
def scope_demo():
    local_value = 100
    print("Local Variable:", local_value)
    print("Global Operation Count:", operations_count)


# Functional Data Pipeline
def data_pipeline(numbers):
    clean_data = list(filter(lambda x: x >= 0, numbers))
    even_numbers = list(filter(lambda x: x % 2 == 0, clean_data))
    discounted_values = list(map(lambda x: x * 0.90, even_numbers))
    squared_values = list(map(lambda x: x ** 2, even_numbers))

    print("Original Data:", numbers)
    print("Cleaned Data:", clean_data)
    print("Even Numbers:", even_numbers)
    print("Discounted Values:", discounted_values)
    print("Squared Values:", squared_values)


# Main Menu
while True:

    print("\n===== FUNCTIONAL DATA PIPELINE MENU =====")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Scope Demonstration")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            n = int(input("Enter number of terms: "))

            if n < 0:
                print("Enter a non-negative number.")
                continue

            print("Fibonacci Series:")
            for i in range(n):
                print(fibonacci(i), end=" ")

            print()

        elif choice == 2:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Factorial is not defined for negative numbers.")
                continue

            print("Factorial:", factorial(n))

        elif choice == 3:
            numbers = list(map(int, input(
                "Enter numbers separated by space: ").split()))

            print("Sum:", recursive_sum(numbers))

        elif choice == 4:
            arr = list(map(int, input(
                "Enter sorted numbers separated by space: ").split()))

            if arr != sorted(arr):
                print("Please enter numbers in sorted order.")
                continue

            key = int(input("Enter element to search: "))
            result = binary_search(arr, key)

            if result == -1:
                print("Element not found.")
            else:
                print("Element found at index:", result)

        elif choice == 5:
            student_details("Bharti")
            print("\nUsing Keyword Arguments:")
            student_details(course="Python", name="Bharti")

        elif choice == 6:
            scope_demo()

        elif choice == 7:
            numbers = list(map(int, input(
                "Enter numbers separated by space: ").split()))

            data_pipeline(numbers)

        elif choice == 8:
            print("Total Operations Executed:", operations_count)
            print("Program Exited Successfully!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Invalid input! Please enter valid values.")