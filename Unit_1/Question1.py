while True:
    print("\n===== NUMBER OPERATIONS MENU =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Enter a numeric choice.")
        continue

    if choice == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Prime factors not available for this number.")
        else:
            print("Prime factors:")
            num = n

            for i in range(2, num + 1):
                while num % i == 0:
                    print(i, end=" ")
                    num //= i

            print()

            count = 0
            for i in range(2, n):
                if n % i == 0:
                    count += 1

            if count == 0:
                print(n, "is a Prime Number")
            else:
                print(n, "is not a Prime Number")

    elif choice == 2:
        n = int(input("Enter a number: "))

        # Armstrong Check
        temp = n
        digits = len(str(abs(n)))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if n >= 0 and total == n:
            print(n, "is an Armstrong Number")
        else:
            print(n, "is not an Armstrong Number")

        # Palindrome Check
        original = n
        reverse = 0
        temp = abs(n)

        while temp > 0:
            digit = temp % 10
            reverse = reverse * 10 + digit
            temp //= 10

        if n >= 0 and reverse == n:
            print(n, "is a Palindrome")
        else:
            print(n, "is not a Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x = abs(a)
        y = abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        if a == 0 and b == 0:
            print("GCD and LCM are undefined.")
        else:
            print("GCD =", gcd)

            if gcd != 0:
                lcm = abs(a * b) // gcd
            else:
                lcm = 0

            print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
        else:
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
        continue
