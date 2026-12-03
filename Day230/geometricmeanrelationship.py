import math

def geometricmeanrelationship():
    while True:
        print("Geometric Mean Relationship Analyzer :")
        print("1. Find geometric mean of two numbers")
        print("2. Find unknown number using geometric mean")
        print("3. Find altitude using hypotenuse segments")
        print("4. Find hypotenuse segment using geometric mean")
        print("5. Verify geometric mean relationship")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if a > 0 and b > 0:
                mean = math.sqrt(a * b)
                print("Geometric Mean =", round(mean, 2))
            else:
                print("Numbers must be positive.")

        elif choice == "2":
            mean = float(input("Enter geometric mean: "))
            a = float(input("Enter known number: "))

            if mean > 0 and a > 0:
                b = (mean ** 2) / a
                print("Unknown number =", round(b, 2))
            else:
                print("Values must be positive.")

        elif choice == "3":
            p = float(input("Enter first hypotenuse segment: "))
            q = float(input("Enter second hypotenuse segment: "))

            if p > 0 and q > 0:
                altitude = math.sqrt(p * q)
                print("Altitude =", round(altitude, 2))
            else:
                print("Segments must be positive.")

        elif choice == "4":
            a = float(input("Enter perpendicular side: "))
            p = float(input("Enter adjacent hypotenuse segment: "))

            if a > 0 and p > 0:
                q = (a ** 2) / p
                print("Other hypotenuse segment =", round(q, 2))
            else:
                print("Values must be positive.")

        elif choice == "5":
            mean = float(input("Enter geometric mean: "))
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if mean > 0 and a > 0 and b > 0:
                if math.isclose(mean ** 2, a * b, rel_tol=1e-6):
                    print("Geometric mean relationship is verified.")
                else:
                    print("Geometric mean relationship is not satisfied.")
            else:
                print("Values must be positive.")

        elif choice == "6":
            print("Exiting analyzer.")
            break

        else:
            print("Invalid choice. Try again.")

geometricmeanrelationship()