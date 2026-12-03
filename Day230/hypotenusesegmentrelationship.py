import math

def hypotenusesegmentrelationship():
    while True:
        print("Hypotenuse Segment Relationship Tester :")
        print("1. Find hypotenuse using two segments")
        print("2. Find altitude using two hypotenuse segments")
        print("3. Verify altitude-segment relationship")
        print("4. Find unknown segment")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            p = float(input("Enter first hypotenuse segment: "))
            q = float(input("Enter second hypotenuse segment: "))

            if p > 0 and q > 0:
                hypotenuse = p + q
                print("Hypotenuse =", round(hypotenuse, 2))
            else:
                print("Segments must be positive.")

        elif choice == "2":
            p = float(input("Enter first hypotenuse segment: "))
            q = float(input("Enter second hypotenuse segment: "))

            if p > 0 and q > 0:
                altitude = math.sqrt(p * q)
                print("Altitude =", round(altitude, 2))
            else:
                print("Segments must be positive.")

        elif choice == "3":
            p = float(input("Enter first hypotenuse segment: "))
            q = float(input("Enter second hypotenuse segment: "))
            h = float(input("Enter altitude: "))

            if p > 0 and q > 0 and h > 0:
                expected = p * q
                actual = h ** 2

                print("Altitude squared =", round(actual, 2))
                print("Segment product =", round(expected, 2))

                if math.isclose(actual, expected, rel_tol=1e-6):
                    print("Relationship verified.")
                else:
                    print("Relationship not satisfied.")
            else:
                print("Values must be positive.")

        elif choice == "4":
            h = float(input("Enter altitude: "))
            p = float(input("Enter known hypotenuse segment: "))

            if h > 0 and p > 0:
                q = (h ** 2) / p
                print("Unknown segment =", round(q, 2))
            else:
                print("Values must be positive.")

        elif choice == "5":
            print("Exiting calculator.")
            break

        else:
            print("Invalid choice. Try again.")

hypotenusesegmentrelationship()