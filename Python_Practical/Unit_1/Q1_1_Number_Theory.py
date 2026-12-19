
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        try:
            num = int(input("Enter a positive number: "))
            if num <= 0:
                print("Please enter a positive number.")
                continue
        except ValueError:
            print("Invalid number!")
            continue

        # Prime check
        is_prime = num > 1

        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num, "is a Prime Number")
        else:
            print(num, "is not a Prime Number")

        # Prime factors
        n = num
        factors = []
        divisor = 2

        while n > 1:
            if n % divisor == 0:
                factors.append(divisor)
                n //= divisor
            else:
                divisor += 1

        print("Prime Factors:", factors)

    elif choice == 2:
        try:
            num = int(input("Enter a number: "))
        except ValueError:
            print("Invalid number!")
            continue

        # Armstrong check
        digits = str(abs(num))
        power = len(digits)
        total = sum(int(d) ** power for d in digits)

        if num >= 0 and total == num:
            print(num, "is an Armstrong Number")
        else:
            print(num, "is not an Armstrong Number")

        # Palindrome check
        reverse = digits[::-1]

        if str(num) == reverse:
            print(num, "is a Palindrome")
        else:
            print(num, "is not a Palindrome")

    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
        except ValueError:
            print("Invalid input!")
            continue

        gcd = math.gcd(a, b)

        if a == 0 and b == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))
            if rows <= 0:
                print("Enter a positive number of rows.")
                continue
        except ValueError:
            print("Invalid input!")
            continue

        # Numeric pyramid
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program terminated. Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
        continue