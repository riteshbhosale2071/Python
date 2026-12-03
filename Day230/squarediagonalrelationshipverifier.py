import math

def squarediagonalrelationshipverifier():
    while True:
        print("Square Diagonal Relationship Verifier :")
        print("1. Find diagonal using side")
        print("2. Find side using diagonal")
        print("3. Find area using diagonal")
        print("4. Find perimeter using diagonal")
        print("5. Verify square diagonal relationship")
        print("6. Find both diagonals and check equality")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            side = float(input("Enter square side: "))

            if side > 0:
                diagonal = side * math.sqrt(2)
                print("Diagonal =", round(diagonal, 2))
            else:
                print("Side must be positive.")

        elif choice == "2":
            diagonal = float(input("Enter square diagonal: "))

            if diagonal > 0:
                side = diagonal / math.sqrt(2)
                print("Side =", round(side, 2))
            else:
                print("Diagonal must be positive.")

        elif choice == "3":
            diagonal = float(input("Enter square diagonal: "))

            if diagonal > 0:
                area = (diagonal ** 2) / 2
                print("Area =", round(area, 2))
            else:
                print("Diagonal must be positive.")

        elif choice == "4":
            diagonal = float(input("Enter square diagonal: "))

            if diagonal > 0:
                side = diagonal / math.sqrt(2)
                perimeter = 4 * side
                print("Perimeter =", round(perimeter, 2))
            else:
                print("Diagonal must be positive.")

        elif choice == "5":
            side = float(input("Enter square side: "))
            diagonal = float(input("Enter square diagonal: "))

            if side > 0 and diagonal > 0:
                expected = side * math.sqrt(2)

                print("Expected diagonal =", round(expected, 2))

                if math.isclose(diagonal, expected, rel_tol=1e-6):
                    print("Square diagonal relationship is verified.")
                else:
                    print("Square diagonal relationship is not satisfied.")
            else:
                print("Values must be positive.")

        elif choice == "6":
            diagonal1 = float(input("Enter first diagonal: "))
            diagonal2 = float(input("Enter second diagonal: "))

            if diagonal1 > 0 and diagonal2 > 0:
                if math.isclose(diagonal1, diagonal2, rel_tol=1e-6):
                    print("Both diagonals are equal.")
                    print("The diagonal equality is verified.")
                else:
                    print("Diagonals are not equal.")
            else:
                print("Diagonals must be positive.")

        elif choice == "7":
            print("Exiting verifier.")
            break

        else:
            print("Invalid choice. Try again.")

squarediagonalrelationshipverifier()