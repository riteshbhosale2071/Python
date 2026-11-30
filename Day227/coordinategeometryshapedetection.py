import math

def coordinategeometryshapedetection():
    print("Coordinate Geometry Shape Detection System")
    print("1. Detect Triangle")
    print("2. Detect Square")
    print("3. Detect Rectangle")
    print("4. Detect Rhombus")
    print("5. Detect Parallelogram")
    print("6. Detect Kite")
    print("7. Detect Trapezium")
    print("8. Calculate Area and Perimeter")

    choice = input("Enter your choice (1-8): ")

    if choice not in ("1", "2", "3", "4", "5", "6", "7", "8"):
        print("Invalid choice.")
        return

    points = []
    print("Enter the four vertices in order (clockwise or anticlockwise):")

    for i in range(4):
        x = float(input(f"Enter x-coordinate of point {i + 1}: "))
        y = float(input(f"Enter y-coordinate of point {i + 1}: "))
        points.append((x, y))

    def distance(p1, p2):
        return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

    def cross(a, b, c):
        return ((b[0] - a[0]) * (c[1] - b[1]) -
                (b[1] - a[1]) * (c[0] - b[0]))

    def dot(a, b, c):
        return ((a[0] - b[0]) * (c[0] - b[0]) +
                (a[1] - b[1]) * (c[1] - b[1]))

    def equal(a, b):
        return math.isclose(a, b, rel_tol=1e-7, abs_tol=1e-7)

    sides = [distance(points[i], points[(i + 1) % 4]) for i in range(4)]
    diagonals = [distance(points[0], points[2]), distance(points[1], points[3])]

    if any(equal(side, 0) for side in sides):
        print("Invalid quadrilateral: consecutive vertices must be distinct.")
        return

    crosses = [cross(points[i], points[(i + 1) % 4], points[(i + 2) % 4]) for i in range(4)]

    if any(equal(value, 0) for value in crosses):
        print("Invalid or degenerate quadrilateral.")
        return

    if not (all(value > 0 for value in crosses) or all(value < 0 for value in crosses)):
        print("The vertices do not form a convex quadrilateral.")
        return

    area = abs(sum(
        points[i][0] * points[(i + 1) % 4][1] -
        points[(i + 1) % 4][0] * points[i][1]
        for i in range(4)
    )) / 2

    perimeter = sum(sides)

    parallel1 = equal(
        (points[1][0] - points[0][0]) * (points[3][0] - points[2][0]) +
        (points[1][1] - points[0][1]) * (points[3][1] - points[2][1]), 0
    )

    parallel2 = equal(
        (points[2][0] - points[1][0]) * (points[0][0] - points[3][0]) +
        (points[2][1] - points[1][1]) * (points[0][1] - points[3][1]), 0
    )

    right_angle = all(
        equal(dot(points[i], points[(i + 1) % 4], points[(i + 2) % 4]), 0)
        for i in range(4)
    )

    parallelogram = parallel1 and parallel2
    rhombus = all(equal(sides[0], side) for side in sides[1:])
    rectangle = parallelogram and right_angle
    square = rectangle and rhombus
    kite = (equal(sides[0], sides[1]) and equal(sides[2], sides[3])) or (
        equal(sides[1], sides[2]) and equal(sides[3], sides[0])
    )
    trapezium = parallel1 or parallel2

    if choice == "1":
        print("Four points form a quadrilateral, not a triangle.")
    elif choice == "2":
        print("Square" if square else "Not a square.")
    elif choice == "3":
        print("Rectangle" if rectangle else "Not a rectangle.")
    elif choice == "4":
        print("Rhombus" if rhombus else "Not a rhombus.")
    elif choice == "5":
        print("Parallelogram" if parallelogram else "Not a parallelogram.")
    elif choice == "6":
        print("Kite" if kite else "Not a kite.")
    elif choice == "7":
        print("Trapezium" if trapezium else "Not a trapezium.")
    elif choice == "8":
        print("Area =", round(area, 2), "square units")
        print("Perimeter =", round(perimeter, 2), "units")

    print("Side Lengths =", [round(s, 2) for s in sides])
    print("Diagonal Lengths =", [round(d, 2) for d in diagonals])

coordinategeometryshapedetection()