
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 2
# Question: 2.2

# Global operation counter
total_operations = 0


def count_operation():
    global total_operations
    total_operations += 1


# Recursive Fibonacci
def fibonacci(n):
    count_operation()

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    count_operation()

    if n <= 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def recursive_sum(numbers):
    count_operation()

    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low=0, high=None):
    count_operation()

    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)

    else:
        return binary_search(arr, target, mid + 1, high)


# Default and Keyword Arguments
def calculate_discount(price, discount=10):
    count_operation()

    final_price = price - (price * discount / 100)
    return final_price


# Local and Global Scope
def scope_demo(value):
    local_variable = value * 2
    count_operation()

    print("Local Variable:", local_variable)
    print("Global Operations:", total_operations)


# Functional Data Pipeline
def data_pipeline(numbers):

    # Remove negative numbers
    cleaned = list(filter(lambda x: x >= 0, numbers))

    # Extract even numbers
    evens = list(filter(lambda x: x % 2 == 0, cleaned))

    # Apply 10% discount
    discounted = list(map(lambda x: x * 0.90, evens))

    # Calculate squares
    squared = list(map(lambda x: x ** 2, evens))

    print("\nOriginal List:", numbers)
    print("Cleaned List:", cleaned)
    print("Even Numbers:", evens)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== FUNCTIONAL DATA TOOLKIT =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Show Total Operations")
    print("9. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        try:
            n = int(input("Enter number of terms: "))

            if n < 0 or n > 30:
                print("Enter a number between 0 and 30.")
                continue

            print("Fibonacci Sequence:")

            for i in range(n):
                print(fibonacci(i), end=" ")

            print()

        except ValueError:
            print("Invalid input!")

    elif choice == 2:
        try:
            n = int(input("Enter a number: "))

            if n < 0 or n > 1000:
                print("Enter a number between 0 and 1000.")
                continue

            print("Factorial:", factorial(n))

        except ValueError:
            print("Invalid input!")

    elif choice == 3:
        try:
            numbers = list(map(int, input(
                "Enter numbers separated by spaces: "
            ).split()))

            print("Recursive Sum:", recursive_sum(numbers))

        except ValueError:
            print("Enter valid integers!")

    elif choice == 4:
        try:
            arr = list(map(int, input(
                "Enter sorted numbers separated by spaces: "
            ).split()))

            target = int(input("Enter target number: "))

            if arr != sorted(arr):
                print("Please enter numbers in sorted order.")
                continue

            result = binary_search(arr, target)

            if result != -1:
                print("Element found at index:", result)
            else:
                print("Element not found!")

        except ValueError:
            print("Invalid input!")

    elif choice == 5:
        try:
            price = float(input("Enter price: "))

            # Default argument
            print("Default Discount:",
                  calculate_discount(price))

            # Keyword argument
            discount = float(input("Enter discount percentage: "))

            print("Custom Discount:",
                  calculate_discount(price, discount=discount))

        except ValueError:
            print("Invalid input!")

    elif choice == 6:
        try:
            value = int(input("Enter a number: "))
            scope_demo(value)

        except ValueError:
            print("Invalid input!")

    elif choice == 7:
        try:
            numbers = list(map(float, input(
                "Enter numbers separated by spaces: "
            ).split()))

            data_pipeline(numbers)

        except ValueError:
            print("Enter valid numbers!")

    elif choice == 8:
        print("Total Operations:", total_operations)

    elif choice == 9:
        print("Program terminated. Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
