# Name: Tamanna Sindhu
# Roll No: 11513
# Unit: 2
# Question No: 2

# Global variable
total_operations = 0


def track_operation():
    global total_operations
    total_operations += 1


# 1. Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# 2. Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# 3. Recursive List Sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


# 4. Recursive Binary Search
def binary_search(arr, low, high, key):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, low, mid - 1, key)

    else:
        return binary_search(arr, mid + 1, high, key)


# 5. Default Arguments
def power(base, exponent=2):
    return base ** exponent


# 6. Keyword Arguments
def student_details(name, course, year):
    print("Name:", name)
    print("Course:", course)
    print("Year:", year)


# 7. Local and Global Scope
def scope_demo():
    local_variable = 100
    print("Local Variable:", local_variable)
    print("Global Operations:", total_operations)


# 8. Data Transformation Pipeline
def data_pipeline(numbers):

    # Remove negative numbers
    cleaned = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    evens = list(filter(lambda x: x % 2 == 0, cleaned))

    # Apply 10% discount
    discounted = list(map(lambda x: x * 0.90, evens))

    # Calculate squares
    squared = list(map(lambda x: x ** 2, evens))

    print("Original List:", numbers)
    print("Cleaned List:", cleaned)
    print("Even Numbers:", evens)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== PYTHON UTILITY MENU =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Total Operations")
    print("10. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        print("Fibonacci Sequence:")
        for i in range(n):
            print(fibonacci(i), end=" ")

        print()
        track_operation()

    elif choice == 2:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        print("Factorial:", factorial(n))
        track_operation()

    elif choice == 3:
        numbers = list(map(int, input(
            "Enter list elements separated by spaces: "
        ).split()))

        print("List Sum:", list_sum(numbers))
        track_operation()

    elif choice == 4:
        arr = list(map(int, input(
            "Enter sorted numbers separated by spaces: "
        ).split()))

        key = int(input("Enter element to search: "))

        result = binary_search(arr, 0, len(arr) - 1, key)

        if result != -1:
            print("Element found at index:", result)
        else:
            print("Element not found.")

        track_operation()

    elif choice == 5:
        base = int(input("Enter base: "))

        print("Default Power:", power(base))
        exponent = int(input("Enter exponent: "))

        print("Custom Power:", power(base, exponent))
        track_operation()

    elif choice == 6:
        student_details(
            year="First Year",
            name="Tamanna",
            course="B.Tech CSE-AI"
        )

        track_operation()

    elif choice == 7:
        scope_demo()
        track_operation()

    elif choice == 8:
        numbers = list(map(int, input(
            "Enter numbers separated by spaces: "
        ).split()))

        data_pipeline(numbers)
        track_operation()

    elif choice == 9:
        print("Total Operations Executed:", total_operations)

    elif choice == 10:
        print("Exiting Python Utility Program.")
        print("Total Operations:", total_operations)
        break

    else:
        print("Invalid choice! Try again.")
        continue
