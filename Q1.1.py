# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 1
# Question Number: 1.1

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def prime_factors(n):
    n = abs(n)
    factors = []
    divisor = 2

    while n > 1:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1

    return factors


def armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return n >= 0 and total == n


def palindrome(n):
    return str(n) == str(n)[::-1]


def gcd_lcm(a, b):
    x, y = abs(a), abs(b)

    while y:
        x, y = y, x % y

    gcd = x
    lcm = 0 if a == 0 or b == 0 else abs(a * b) // gcd

    return gcd, lcm


def number_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")

        for j in range(1, i + 1):
            print(j, end=" ")

        print()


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

        if choice == 1:
            n = int(input("Enter a number: "))

            if is_prime(n):
                print(n, "is a Prime Number")
            else:
                print(n, "is not a Prime Number")

            print("Prime Factors:", prime_factors(n))

        elif choice == 2:
            n = int(input("Enter a number: "))

            if armstrong(n):
                print(n, "is an Armstrong Number")
            else:
                print(n, "is not an Armstrong Number")

            if palindrome(n):
                print(n, "is a Palindrome")
            else:
                print(n, "is not a Palindrome")

        elif choice == 3:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))

            g, l = gcd_lcm(a, b)

            print("GCD =", g)
            print("LCM =", l)

        elif choice == 4:
            rows = int(input("Enter number of rows: "))

            if rows <= 0:
                print("Rows must be positive.")
                continue

            number_pyramid(rows)

        elif choice == 5:
            pass

        elif choice == 6:
            print("Program Exited Successfully!")
            break

        else:
            print("Invalid choice! Try again.")
            continue

    except ValueError:
        print("Invalid input! Please enter numeric values.")
        continue