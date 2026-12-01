import math

def coordinatebasedtriangle():
    print("Coordinate-Based Triangle Analyzer")
    print("1. Calculate Side Lengths")
    print("2. Calculate Perimeter and Area")
    print("3. Identify Triangle Type")
    print("4. Calculate Centroid")
    print("5. Calculate Midpoints")
    print("6. Calculate Medians")
    print("7. Check Right-Angled Triangle")
    print("8. Complete Triangle Analysis")

    choice = input("Enter your choice (1-8): ")

    if choice not in ("1", "2", "3", "4", "5", "6", "7", "8"):
        print("Invalid choice.")
        return

    points = []
    for name in ("A", "B", "C"):
        x = float(input(f"Enter {name} x-coordinate: "))
        y = float(input(f"Enter {name} y-coordinate: "))
        points.append((x, y))

    a, b, c = points

    def distance(p1, p2):
        return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

    ab = distance(a, b)
    bc = distance(b, c)
    ca = distance(c, a)

    cross = ((b[0] - a[0]) * (c[1] - a[1]) -
             (b[1] - a[1]) * (c[0] - a[0]))

    if math.isclose(cross, 0, abs_tol=1e-9):
        print("The points are collinear and do not form a triangle.")
        return

    area = abs(cross) / 2
    perimeter = ab + bc + ca

    centroid = (
        (a[0] + b[0] + c[0]) / 3,
        (a[1] + b[1] + c[1]) / 3
    )

    midpoints = [
        ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2),
        ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2),
        ((c[0] + a[0]) / 2, (c[1] + a[1]) / 2)
    ]

    medians = [
        distance(a, midpoints[1]),
        distance(b, midpoints[2]),
        distance(c, midpoints[0])
    ]

    sides = sorted([ab, bc, ca])
    right = math.isclose(
        sides[0] ** 2 + sides[1] ** 2,
        sides[2] ** 2,
        rel_tol=1e-7,
        abs_tol=1e-7
    )

    if math.isclose(ab, bc, rel_tol=1e-7) and math.isclose(bc, ca, rel_tol=1e-7):
        triangle_type = "Equilateral"
    elif (math.isclose(ab, bc, rel_tol=1e-7) or
          math.isclose(bc, ca, rel_tol=1e-7) or
          math.isclose(ca, ab, rel_tol=1e-7)):
        triangle_type = "Isosceles"
    else:
        triangle_type = "Scalene"

    if choice in ("1", "8"):
        print("AB =", round(ab, 2))
        print("BC =", round(bc, 2))
        print("CA =", round(ca, 2))

    if choice in ("2", "8"):
        print("Perimeter =", round(perimeter, 2), "units")
        print("Area =", round(area, 2), "square units")

    if choice in ("3", "8"):
        print("Triangle Type =", triangle_type)
        print("Angle Type =", "Right-Angled" if right else
              "Acute-Angled" if sides[0] ** 2 + sides[1] ** 2 > sides[2] ** 2
              else "Obtuse-Angled")

    if choice in ("4", "8"):
        print("Centroid =", tuple(round(x, 2) for x in centroid))

    if choice in ("5", "8"):
        print("Midpoint of AB =", tuple(round(x, 2) for x in midpoints[0]))
        print("Midpoint of BC =", tuple(round(x, 2) for x in midpoints[1]))
        print("Midpoint of CA =", tuple(round(x, 2) for x in midpoints[2]))

    if choice in ("6", "8"):
        print("Median from A =", round(medians[0], 2))
        print("Median from B =", round(medians[1], 2))
        print("Median from C =", round(medians[2], 2))

    if choice in ("7", "8"):
        print("Right-Angled Triangle:", "Yes" if right else "No")

coordinatebasedtriangle()