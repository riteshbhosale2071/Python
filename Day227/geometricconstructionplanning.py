import math

def geometricconstructionplanning():
    print("Geometric Construction Planning Assistant")
    print("1. Construct Perpendicular Bisector")
    print("2. Construct Angle Bisector")
    print("3. Construct Equilateral Triangle")
    print("4. Construct Triangle Using SSS")
    print("5. Construct Triangle Using SAS")
    print("6. Construct Triangle Using ASA")
    print("7. Construct Perpendicular Line")
    print("8. Construct Parallel Line")
    print("9. Construct Circle")

    choice = input("Enter your construction choice (1-9): ")

    if choice == "1":
        length = float(input("Enter line segment length: "))
        if length <= 0:
            print("Length must be positive.")
            return
        print("Construction Steps:")
        print("1. Draw a line segment of length", length)
        print("2. Set compass radius greater than half the segment.")
        print("3. Draw arcs from both endpoints above and below the segment.")
        print("4. Join the two arc intersection points.")
        print("Result: Perpendicular bisector constructed.")

    elif choice == "2":
        angle = float(input("Enter angle in degrees: "))
        if not 0 < angle < 180:
            print("Invalid angle.")
            return
        print("Construction Steps:")
        print("1. Draw the given angle of", angle, "degrees.")
        print("2. Draw an arc from the vertex intersecting both arms.")
        print("3. Draw equal arcs from the two intersection points.")
        print("4. Join the vertex to the new arc intersection.")
        print("Bisected Angles =", angle / 2, "degrees each.")

    elif choice == "3":
        side = float(input("Enter triangle side length: "))
        if side <= 0:
            print("Side must be positive.")
            return
        height = (math.sqrt(3) / 2) * side
        area = (math.sqrt(3) / 4) * side ** 2
        print("Construction Steps:")
        print("1. Draw a line segment of length", side)
        print("2. Draw equal-radius arcs from both endpoints.")
        print("3. Mark the intersection of the arcs.")
        print("4. Join the intersection point to both endpoints.")
        print("Triangle Height =", round(height, 2))
        print("Triangle Area =", round(area, 2))

    elif choice == "4":
        a = float(input("Enter first side: "))
        b = float(input("Enter second side: "))
        c = float(input("Enter third side: "))
        if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
            print("Invalid triangle dimensions.")
            return
        print("Construction Steps:")
        print("1. Draw the base of length", a)
        print("2. Draw an arc of radius", b, "from one endpoint.")
        print("3. Draw an arc of radius", c, "from the other endpoint.")
        print("4. Join the arc intersection to both endpoints.")
        print("SSS Triangle construction is possible.")

    elif choice == "5":
        a = float(input("Enter base length: "))
        b = float(input("Enter second side length: "))
        angle = float(input("Enter included angle in degrees: "))
        if a <= 0 or b <= 0 or not 0 < angle < 180:
            print("Invalid measurements.")
            return
        c = math.sqrt(a ** 2 + b ** 2 - 2 * a * b * math.cos(math.radians(angle)))
        print("Construction Steps:")
        print("1. Draw the base of length", a)
        print("2. Construct an angle of", angle, "degrees at one endpoint.")
        print("3. Mark the second side of length", b, "on the angle arm.")
        print("4. Join the remaining endpoints.")
        print("Third Side =", round(c, 2))

    elif choice == "6":
        angle1 = float(input("Enter first angle in degrees: "))
        angle2 = float(input("Enter second angle in degrees: "))
        side = float(input("Enter included side length: "))
        if not 0 < angle1 < 180 or not 0 < angle2 < 180 or angle1 + angle2 >= 180 or side <= 0:
            print("Invalid measurements.")
            return
        angle3 = 180 - angle1 - angle2
        print("Construction Steps:")
        print("1. Draw the included side of length", side)
        print("2. Construct angle", angle1, "at one endpoint.")
        print("3. Construct angle", angle2, "at the other endpoint.")
        print("4. Extend the angle arms until they meet.")
        print("Third Angle =", angle3, "degrees")

    elif choice == "7":
        print("Construction Steps:")
        print("1. Draw the given line and mark the required point.")
        print("2. Mark two points at equal distances on the line.")
        print("3. Draw equal arcs from these points.")
        print("4. Join the arc intersection to the required point.")
        print("Result: Perpendicular line constructed.")

    elif choice == "8":
        print("Construction Steps:")
        print("1. Draw the given line and mark an external point.")
        print("2. Construct a perpendicular to the given line.")
        print("3. Construct another perpendicular through the external point.")
        print("Result: Parallel line constructed.")

    elif choice == "9":
        radius = float(input("Enter circle radius: "))
        if radius <= 0:
            print("Radius must be positive.")
            return
        print("Construction Steps:")
        print("1. Mark the centre point.")
        print("2. Set compass opening to", radius)
        print("3. Place compass needle at the centre.")
        print("4. Rotate the compass to draw the circle.")
        print("Circumference =", round(2 * math.pi * radius, 2))
        print("Area =", round(math.pi * radius ** 2, 2))

    else:
        print("Invalid choice.")

geometricconstructionplanning()