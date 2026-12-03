import math

def righttrianglesidecombination():
    while True:
        print("Right Triangle Side Combination Finder :")
        print("1. Find hypotenuse using two sides")
        print("2. Find missing side using hypotenuse and one side")
        print("3. Find all sides using one side and an angle")
        print("4. Check whether three sides form a right triangle")
        print("5. Generate Pythagorean triplets up to a limit")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                c = math.sqrt(a**2 + b**2)
                print("Hypotenuse =", round(c, 2))
            else:
                print("Sides must be positive.")

        elif choice == "2":
            c = float(input("Enter hypotenuse: "))
            a = float(input("Enter known side: "))

            if c > a > 0:
                b = math.sqrt(c**2 - a**2)
                print("Missing side =", round(b, 2))
            else:
                print("Invalid triangle measurements.")

        elif choice == "3":
            a = float(input("Enter one perpendicular side: "))
            angle = float(input("Enter angle in degrees: "))

            if a > 0 and 0 < angle < 90:
                radians = math.radians(angle)
                b = a * math.tan(radians)
                c = a / math.cos(radians)

                print("Other perpendicular side =", round(b, 2))
                print("Hypotenuse =", round(c, 2))
            else:
                print("Enter a positive side and an angle between 0 and 90.")

        elif choice == "4":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0:
                sides = sorted([a, b, c])

                if math.isclose(sides[0]**2 + sides[1]**2,
                                sides[2]**2, rel_tol=1e-6):
                    print("These sides form a right triangle.")
                else:
                    print("These sides do not form a right triangle.")
            else:
                print("Sides must be positive.")

        elif choice == "5":
            limit = int(input("Enter maximum side length: "))

            if limit >= 5:
                print("Pythagorean Triplets:")

                found = False
                for a in range(1, limit + 1):
                    for b in range(a + 1, limit + 1):
                        c = math.sqrt(a**2 + b**2)

                        if c.is_integer() and c <= limit:
                            print(a, b, int(c))
                            found = True

                if not found:
                    print("No triplets found.")
            else:
                print("Limit must be at least 5.")

        elif choice == "6":
            print("Exiting finder.")
            break

        else:
            print("Invalid choice. Try again.")

righttrianglesidecombination()