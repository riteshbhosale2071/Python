import math

def specialrighttriangleidentifier():

    while True:
        print("\nSpecial Right Triangle Identifier")
        print("1. Identify 45-45-90 Triangle")
        print("2. Identify 30-60-90 Triangle")
        print("3. Check Right Triangle")
        print("4. Identify Special Triangle from Angles")
        print("5. Identify Special Triangle from Side Ratios")
        print("6. Calculate Missing Side of 45-45-90 Triangle")
        print("7. Calculate Missing Side of 30-60-90 Triangle")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            a = float(input("Enter first equal side: "))
            b = float(input("Enter second equal side: "))
            hypotenuse = float(input("Enter hypotenuse: "))

            if min(a, b, hypotenuse) > 0:
                if (math.isclose(a, b, rel_tol=1e-6)
                        and math.isclose(hypotenuse, a * math.sqrt(2), rel_tol=1e-6)):
                    print("This is a 45-45-90 special right triangle.")
                else:
                    print("This is not a 45-45-90 triangle.")
            else:
                print("All sides must be positive.")

        elif choice == "2":
            short = float(input("Enter shortest side: "))
            long = float(input("Enter longer side: "))
            hypotenuse = float(input("Enter hypotenuse: "))

            if min(short, long, hypotenuse) > 0:
                if (math.isclose(long, short * math.sqrt(3), rel_tol=1e-6)
                        and math.isclose(hypotenuse, 2 * short, rel_tol=1e-6)):
                    print("This is a 30-60-90 special right triangle.")
                else:
                    print("This is not a 30-60-90 triangle.")
            else:
                print("All sides must be positive.")

        elif choice == "3":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter longest side: "))

            if min(a, b, c) > 0 and a + b > c:
                if math.isclose(a**2 + b**2, c**2, rel_tol=1e-6):
                    print("It is a right triangle.")
                else:
                    print("It is not a right triangle.")
            else:
                print("Invalid triangle side lengths.")

        elif choice == "4":
            a = float(input("Enter first angle: "))
            b = float(input("Enter second angle: "))
            c = float(input("Enter third angle: "))

            if (min(a, b, c) > 0
                    and math.isclose(a + b + c, 180, abs_tol=1e-6)):
                angles = sorted([a, b, c])

                if (math.isclose(angles[0], 45, abs_tol=1e-6)
                        and math.isclose(angles[1], 45, abs_tol=1e-6)
                        and math.isclose(angles[2], 90, abs_tol=1e-6)):
                    print("45-45-90 Special Right Triangle.")
                elif (math.isclose(angles[0], 30, abs_tol=1e-6)
                        and math.isclose(angles[1], 60, abs_tol=1e-6)
                        and math.isclose(angles[2], 90, abs_tol=1e-6)):
                    print("30-60-90 Special Right Triangle.")
                else:
                    print("Valid triangle, but not a standard special right triangle.")
            else:
                print("Invalid angles. Their sum must be 180 degrees.")

        elif choice == "5":
            a = float(input("Enter shortest side: "))
            b = float(input("Enter middle side: "))
            c = float(input("Enter longest side: "))

            if min(a, b, c) > 0:
                if (math.isclose(a, b, rel_tol=1e-6)
                        and math.isclose(c, a * math.sqrt(2), rel_tol=1e-6)):
                    print("Side ratio is 1 : 1 : √2.")
                    print("45-45-90 Special Right Triangle.")

                elif (math.isclose(b, a * math.sqrt(3), rel_tol=1e-6)
                        and math.isclose(c, 2 * a, rel_tol=1e-6)):
                    print("Side ratio is 1 : √3 : 2.")
                    print("30-60-90 Special Right Triangle.")

                else:
                    print("Not a standard special right triangle.")
            else:
                print("All sides must be positive.")

        elif choice == "6":
            side = float(input("Enter one equal leg: "))

            if side > 0:
                other = side
                hypotenuse = side * math.sqrt(2)

                print("First Leg:", side)
                print("Second Leg:", other)
                print("Hypotenuse:", hypotenuse)
            else:
                print("Side length must be positive.")

        elif choice == "7":
            print("1. Find Longer Side")
            print("2. Find Hypotenuse")
            print("3. Find Shortest Side")

            option = input("Enter your choice: ")

            if option == "1":
                short = float(input("Enter shortest side: "))
                if short > 0:
                    print("Longer Side:", short * math.sqrt(3))
                else:
                    print("Side must be positive.")

            elif option == "2":
                short = float(input("Enter shortest side: "))
                if short > 0:
                    print("Hypotenuse:", 2 * short)
                else:
                    print("Side must be positive.")

            elif option == "3":
                hypotenuse = float(input("Enter hypotenuse: "))
                if hypotenuse > 0:
                    print("Shortest Side:", hypotenuse / 2)
                else:
                    print("Hypotenuse must be positive.")

            else:
                print("Invalid choice.")

        elif choice == "N":
            print("Exiting Special Right Triangle Identifier.")
            break

        else:
            print("Invalid choice. Please try again.")

specialrighttriangleidentifier()