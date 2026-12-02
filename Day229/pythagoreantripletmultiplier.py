def pythagoreantripletmultiplier():
    print("Pythagorean Triplet Multiplier :")

    while True:
        print("\n1. Multiply a Pythagorean triplet")
        print("2. Generate triplet using two numbers")
        print("3. Generate multiple triplets")
        print("4. Check whether three numbers form a triplet")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = int(input("Enter first triplet value: "))
            b = int(input("Enter second triplet value: "))
            c = int(input("Enter third triplet value: "))
            k = int(input("Enter multiplier: "))

            if min(a, b, c, k) <= 0:
                print("All values must be positive integers.")
            elif a**2 + b**2 == c**2:
                print("Original triplet:", a, b, c)
                print("Multiplied triplet:", a*k, b*k, c*k)
            else:
                print("The entered numbers are not a Pythagorean triplet.")

        elif choice == "2":
            m = int(input("Enter first positive integer: "))
            n = int(input("Enter second positive integer: "))

            if m <= 0 or n <= 0 or m == n:
                print("Enter two different positive integers.")
            else:
                if m < n:
                    m, n = n, m

                a = m**2 - n**2
                b = 2*m*n
                c = m**2 + n**2

                print("Generated triplet:", a, b, c)

        elif choice == "3":
            a = int(input("Enter first triplet value: "))
            b = int(input("Enter second triplet value: "))
            c = int(input("Enter third triplet value: "))
            limit = int(input("Enter number of multiplications: "))

            if min(a, b, c, limit) <= 0:
                print("All values must be positive integers.")
            elif a**2 + b**2 == c**2:
                print("\nGenerated Pythagorean Triplets:")

                for k in range(1, limit + 1):
                    print(k, "x", (a, b, c), "=", (a*k, b*k, c*k))
            else:
                print("The entered numbers are not a Pythagorean triplet.")

        elif choice == "4":
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            c = int(input("Enter third number: "))

            if min(a, b, c) <= 0:
                print("Enter positive integers.")
            else:
                x, y, z = sorted([a, b, c])

                if x**2 + y**2 == z**2:
                    print("These numbers form a Pythagorean triplet.")
                else:
                    print("These numbers do not form a Pythagorean triplet.")

        elif choice == "5":
            print("Exiting Pythagorean Triplet Multiplier.")
            break

        else:
            print("Invalid choice. Please try again.")

pythagoreantripletmultiplier()