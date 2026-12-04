def cyclicquadrilateraldiagonalanalyzer():
    while True:
        print("Cyclic Quadrilateral Diagonal Analyzer :")
        print("1. Calculate Diagonal Length using Ptolemy's Theorem")
        print("2. Find Missing Side Length")
        print("3. Verify Ptolemy's Theorem")
        print("4. Calculate Product of Diagonals")
        print("5. Check if Quadrilateral is Cyclic")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first pair of opposite sides: "))
            b = float(input("Enter second pair of opposite sides: "))
            c = float(input("Enter first diagonal length: "))

            if min(a, b, c) <= 0:
                print("Lengths must be positive.")
            else:
                product = a * b + c * 0
                # Enter the remaining opposite side and diagonal.
                d = float(input("Enter remaining opposite side length: "))
                e = float(input("Enter second diagonal length: "))

                if min(d, e) <= 0:
                    print("Lengths must be positive.")
                else:
                    diagonal_product = a * d + b * c
                    print("Product of diagonals:", round(diagonal_product, 2))
                    print("Ptolemy's theorem: d1 * d2 = a * c + b * d")

        elif choice == "2":
            diagonal1 = float(input("Enter first diagonal length: "))
            diagonal2 = float(input("Enter second diagonal length: "))
            a = float(input("Enter first opposite side length: "))
            b = float(input("Enter second opposite side length: "))
            c = float(input("Enter third opposite side length: "))

            if min(diagonal1, diagonal2, a, b, c) <= 0:
                print("Lengths must be positive.")
            else:
                missing = (diagonal1 * diagonal2 - a * c) / b

                if missing <= 0:
                    print("No positive missing side length exists.")
                else:
                    print("Missing side length:", round(missing, 2))

        elif choice == "3":
            a = float(input("Enter first opposite side length: "))
            b = float(input("Enter second opposite side length: "))
            c = float(input("Enter third opposite side length: "))
            d = float(input("Enter fourth opposite side length: "))
            diagonal1 = float(input("Enter first diagonal length: "))
            diagonal2 = float(input("Enter second diagonal length: "))

            if min(a, b, c, d, diagonal1, diagonal2) <= 0:
                print("Lengths must be positive.")
            else:
                side_product = a * c + b * d
                diagonal_product = diagonal1 * diagonal2

                print("Sum of opposite side products:", round(side_product, 2))
                print("Product of diagonals:", round(diagonal_product, 2))

                if abs(side_product - diagonal_product) < 0.000001:
                    print("Ptolemy's Theorem is verified.")
                else:
                    print("Ptolemy's Theorem is not verified.")

        elif choice == "4":
            diagonal1 = float(input("Enter first diagonal length: "))
            diagonal2 = float(input("Enter second diagonal length: "))

            if diagonal1 <= 0 or diagonal2 <= 0:
                print("Diagonal lengths must be positive.")
            else:
                product = diagonal1 * diagonal2
                print("Product of diagonals:", round(product, 2))

        elif choice == "5":
            a = float(input("Enter first angle in degrees: "))
            c = float(input("Enter opposite angle in degrees: "))

            if a <= 0 or c <= 0 or a >= 180 or c >= 180:
                print("Enter valid angles between 0 and 180.")
            else:
                total = a + c
                print("Sum of opposite angles:", round(total, 2), "degrees")

                if abs(total - 180) < 0.000001:
                    print("The quadrilateral satisfies the cyclic angle condition.")
                else:
                    print("The quadrilateral does not satisfy the cyclic angle condition.")

        elif choice == "6":
            print("Exiting Cyclic Quadrilateral Diagonal Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

cyclicquadrilateraldiagonalanalyzer()