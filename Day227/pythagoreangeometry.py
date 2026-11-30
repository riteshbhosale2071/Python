import math

def pythagoreangeometry():
    print("Pythagorean Geometry Problem Solver")
    print("1. Calculate Hypotenuse")
    print("2. Calculate Missing Perpendicular Side")
    print("3. Calculate Missing Base Side")
    print("4. Verify Pythagorean Theorem")
    print("5. Calculate Area of Right Triangle")
    print("6. Calculate Perimeter of Right Triangle")
    print("7. Check Pythagorean Triplet")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        a = float(input("Enter first perpendicular side: "))
        b = float(input("Enter second perpendicular side: "))

        if a <= 0 or b <= 0:
            print("Sides must be positive.")
            return

        c = math.sqrt(a ** 2 + b ** 2)
        print("Hypotenuse =", round(c, 2))

    elif choice == "2":
        c = float(input("Enter hypotenuse: "))
        b = float(input("Enter known perpendicular side: "))

        if c <= 0 or b <= 0 or b >= c:
            print("Hypotenuse must be greater than the known side.")
            return

        a = math.sqrt(c ** 2 - b ** 2)
        print("Missing Perpendicular Side =", round(a, 2))

    elif choice == "3":
        c = float(input("Enter hypotenuse: "))
        a = float(input("Enter known base side: "))

        if c <= 0 or a <= 0 or a >= c:
            print("Hypotenuse must be greater than the known side.")
            return

        b = math.sqrt(c ** 2 - a ** 2)
        print("Missing Base Side =", round(b, 2))

    elif choice == "4":
        a = float(input("Enter first side: "))
        b = float(input("Enter second side: "))
        c = float(input("Enter hypotenuse: "))

        if min(a, b, c) <= 0:
            print("All sides must be positive.")
            return

        if math.isclose(a ** 2 + b ** 2, c ** 2, rel_tol=1e-6):
            print("Pythagorean Theorem is verified.")
        else:
            print("Pythagorean Theorem is not satisfied.")

    elif choice == "5":
        a = float(input("Enter first perpendicular side: "))
        b = float(input("Enter second perpendicular side: "))

        if a <= 0 or b <= 0:
            print("Sides must be positive.")
            return

        area = 0.5 * a * b
        print("Triangle Area =", round(area, 2), "square units")

    elif choice == "6":
        a = float(input("Enter first perpendicular side: "))
        b = float(input("Enter second perpendicular side: "))

        if a <= 0 or b <= 0:
            print("Sides must be positive.")
            return

        c = math.sqrt(a ** 2 + b ** 2)
        perimeter = a + b + c
        print("Hypotenuse =", round(c, 2))
        print("Perimeter =", round(perimeter, 2), "units")

    elif choice == "7":
        a = int(input("Enter first positive integer: "))
        b = int(input("Enter second positive integer: "))
        c = int(input("Enter third positive integer: "))

        if min(a, b, c) <= 0:
            print("Numbers must be positive integers.")
            return

        sides = sorted([a, b, c])

        if sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2:
            print("These numbers form a Pythagorean Triplet.")
        else:
            print("These numbers do not form a Pythagorean Triplet.")

    else:
        print("Invalid choice.")

pythagoreangeometry()