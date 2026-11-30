import math

def trianglegeometryrelationship():
    print("Triangle Geometry Relationship Analyzer")
    print("1. Triangle Angle Sum")
    print("2. Exterior Angle Property")
    print("3. Triangle Inequality Theorem")
    print("4. Pythagorean Theorem")
    print("5. Check Triangle Similarity by Side Ratios")
    print("6. Calculate Area Using Heron's Formula")
    print("7. Check Triangle Type")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        a = float(input("Enter first interior angle: "))
        b = float(input("Enter second interior angle: "))
        c = 180 - (a + b)

        if a <= 0 or b <= 0 or c <= 0:
            print("Invalid triangle angles.")
        else:
            print("Third Angle =", round(c, 2), "degrees")

    elif choice == "2":
        a = float(input("Enter first opposite interior angle: "))
        b = float(input("Enter second opposite interior angle: "))
        exterior = a + b

        if a <= 0 or b <= 0 or exterior >= 180:
            print("Invalid triangle angles.")
        else:
            print("Exterior Angle =", round(exterior, 2), "degrees")

    elif choice == "3":
        a = float(input("Enter first side: "))
        b = float(input("Enter second side: "))
        c = float(input("Enter third side: "))

        if min(a, b, c) <= 0:
            print("Sides must be positive.")
        elif a + b > c and a + c > b and b + c > a:
            print("Triangle inequality is satisfied.")
        else:
            print("These sides cannot form a triangle.")

    elif choice == "4":
        a = float(input("Enter first perpendicular side: "))
        b = float(input("Enter second perpendicular side: "))

        if a <= 0 or b <= 0:
            print("Sides must be positive.")
        else:
            hypotenuse = math.sqrt(a ** 2 + b ** 2)
            print("Hypotenuse =", round(hypotenuse, 2))

    elif choice == "5":
        print("Enter sides of Triangle 1:")
        a1 = float(input("Side 1: "))
        b1 = float(input("Side 2: "))
        c1 = float(input("Side 3: "))

        print("Enter corresponding sides of Triangle 2:")
        a2 = float(input("Side 1: "))
        b2 = float(input("Side 2: "))
        c2 = float(input("Side 3: "))

        if min(a1, b1, c1, a2, b2, c2) <= 0:
            print("All sides must be positive.")
            return

        if (a1 + b1 <= c1 or a1 + c1 <= b1 or b1 + c1 <= a1
                or a2 + b2 <= c2 or a2 + c2 <= b2 or b2 + c2 <= a2):
            print("Invalid triangle measurements.")
            return

        ratios = [a1 / a2, b1 / b2, c1 / c2]

        if math.isclose(ratios[0], ratios[1], rel_tol=1e-6) and math.isclose(ratios[1], ratios[2], rel_tol=1e-6):
            print("Triangles are similar.")
        else:
            print("Triangles are not similar.")

    elif choice == "6":
        a = float(input("Enter first side: "))
        b = float(input("Enter second side: "))
        c = float(input("Enter third side: "))

        if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
            print("Invalid triangle sides.")
            return

        s = (a + b + c) / 2
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        print("Triangle Area =", round(area, 2), "square units")

    elif choice == "7":
        a = float(input("Enter first side: "))
        b = float(input("Enter second side: "))
        c = float(input("Enter third side: "))

        if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
            print("Invalid triangle sides.")
            return

        if math.isclose(a, b) and math.isclose(b, c):
            print("Equilateral Triangle")
        elif math.isclose(a, b) or math.isclose(b, c) or math.isclose(a, c):
            print("Isosceles Triangle")
        else:
            print("Scalene Triangle")

        sides = sorted([a, b, c])
        if math.isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2, rel_tol=1e-6):
            print("It is also a Right-Angled Triangle.")
        elif sides[0] ** 2 + sides[1] ** 2 > sides[2] ** 2:
            print("It is an Acute-Angled Triangle.")
        else:
            print("It is an Obtuse-Angled Triangle.")

    else:
        print("Invalid choice.")

trianglegeometryrelationship()