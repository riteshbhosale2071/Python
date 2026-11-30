import math

def cyclicquadrilateralproblem():
    print("Cyclic Quadrilateral Problem Solver")
    print("1. Find Missing Opposite Angle")
    print("2. Verify Cyclic Quadrilateral")
    print("3. Find Exterior Angle")
    print("4. Find Missing Angle Using Three Angles")
    print("5. Calculate All Opposite Angles")
    print("6. Find Central Angle from Inscribed Angle")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        angle = float(input("Enter one interior angle: "))

        if not 0 < angle < 180:
            print("Invalid angle.")
            return

        print("Opposite Angle =", 180 - angle, "degrees")

    elif choice == "2":
        a = float(input("Enter first opposite angle: "))
        b = float(input("Enter second opposite angle: "))
        c = float(input("Enter third opposite angle: "))
        d = float(input("Enter fourth opposite angle: "))

        if not all(0 < x < 180 for x in (a, b, c, d)):
            print("Invalid angles.")
            return

        if (math.isclose(a + b, 180, abs_tol=1e-6)
                and math.isclose(c + d, 180, abs_tol=1e-6)):
            print("The quadrilateral satisfies the cyclic quadrilateral property.")
        else:
            print("The given angles do not establish a cyclic quadrilateral.")

    elif choice == "3":
        angle = float(input("Enter opposite interior angle: "))

        if not 0 < angle < 180:
            print("Invalid angle.")
            return

        print("Exterior Angle =", angle, "degrees")

    elif choice == "4":
        a = float(input("Enter first angle: "))
        b = float(input("Enter second angle: "))
        c = float(input("Enter third angle: "))

        if not all(0 < x < 180 for x in (a, b, c)):
            print("Invalid angles.")
            return

        d = 360 - (a + b + c)

        if not 0 < d < 180:
            print("These angles cannot form a cyclic quadrilateral.")
        else:
            print("Missing Fourth Angle =", round(d, 2), "degrees")

    elif choice == "5":
        a = float(input("Enter first interior angle: "))
        b = float(input("Enter second interior angle: "))

        if not 0 < a < 180 or not 0 < b < 180:
            print("Invalid angles.")
            return

        print("First Opposite Angle =", round(180 - a, 2), "degrees")
        print("Second Opposite Angle =", round(180 - b, 2), "degrees")

    elif choice == "6":
        angle = float(input("Enter inscribed angle: "))

        if not 0 < angle < 180:
            print("Invalid angle.")
            return

        central = 2 * angle
        print("Central Angle =", round(central, 2), "degrees")

    else:
        print("Invalid choice.")

cyclicquadrilateralproblem()