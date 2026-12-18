# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 1, Q : 1.1

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Prime Factors & Prime Check")
    print("2. Armstrong & Palindrome")
    print("3. GCD & LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    # Option 1: Prime Check and Prime Factors
    if choice == 1:
        try:
            num = int(input("Enter a number: "))

            if num < 2:
                print("Enter a number greater than or equal to 2.")
                continue

            is_prime = True
            factors = []

            for i in range(2, num + 1):
                if num % i == 0:
                    factors.append(i)

                    if i != num:
                        is_prime = False

            print("Prime Factors:", factors)

            if is_prime:
                print(num, "is a Prime Number")
            else:
                print(num, "is not a Prime Number")

        except ValueError:
            print("Please enter a valid integer.")

    # Option 2: Armstrong and Palindrome
    elif choice == 2:
        try:
            num = int(input("Enter a number: "))

            if num < 0:
                print("Enter a non-negative number.")
                continue

            original = num
            temp = num
            digits = len(str(num))
            armstrong_sum = 0

            while temp > 0:
                digit = temp % 10
                armstrong_sum += digit ** digits
                temp //= 10

            if armstrong_sum == original:
                print("Armstrong Number")
            else:
                print("Not an Armstrong Number")

            reverse = 0
            temp = num

            while temp > 0:
                digit = temp % 10
                reverse = reverse * 10 + digit
                temp //= 10

            if reverse == original:
                print("Palindrome Number")
            else:
                print("Not a Palindrome Number")

        except ValueError:
            print("Invalid number!")

    # Option 3: GCD and LCM
    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))

            if a == 0 and b == 0:
                print("GCD and LCM are undefined for both zero.")
                continue

            x, y = abs(a), abs(b)

            while y != 0:
                x, y = y, x % y

            gcd = x

            if a == 0 or b == 0:
                lcm = 0
            else:
                lcm = abs(a * b) // gcd

            print("GCD =", gcd)
            print("LCM =", lcm)

        except ValueError:
            print("Please enter valid integers.")

    # Option 4: Numeric Pyramid
    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))

            if rows <= 0:
                print("Rows must be positive.")
                continue

            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

        except ValueError:
            print("Please enter a valid integer.")

    # Option 5: Future Option
    elif choice == 5:
        pass

    # Option 6: Exit
    elif choice == 6:
        print("Thank you! Program exited.")
        break

    else:
        print("Invalid choice! Try again.")
        continue
