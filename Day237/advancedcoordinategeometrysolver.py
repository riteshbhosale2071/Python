import math

def advancedcoordinategeometrysolver():

    while True:
        print("\nAdvanced Coordinate Geometry Solver")
        print("1. Calculate Distance Between Two Points")
        print("2. Calculate Midpoint")
        print("3. Calculate Slope of a Line")
        print("4. Find Equation of a Line")
        print("5. Find Equation of a Circle")
        print("6. Calculate Section Formula")
        print("7. Calculate Triangle Area")
        print("8. Find Centroid of Triangle")
        print("9. Find Intersection of Two Lines")
        print("10. Check Collinearity of Three Points")
        print("11. Find Perpendicular Distance from Point to Line")
        print("12. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))

            distance = math.hypot(x2 - x1, y2 - y1)
            print("Distance =", distance)

        elif choice == "2":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))

            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2
            print("Midpoint =", (mx, my))

        elif choice == "3":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))

            if x1 != x2:
                slope = (y2 - y1) / (x2 - x1)
                print("Slope =", slope)
            else:
                print("Slope is undefined (vertical line).")

        elif choice == "4":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))

            if x1 != x2:
                slope = (y2 - y1) / (x2 - x1)
                intercept = y1 - slope * x1
                print("Line Equation: y =", slope, "x +", intercept)
            elif y1 != y2:
                print("Line Equation: x =", x1)
            else:
                print("Two distinct points are required.")

        elif choice == "5":
            x = float(input("Enter circle centre x-coordinate: "))
            y = float(input("Enter circle centre y-coordinate: "))
            radius = float(input("Enter radius: "))

            if radius > 0:
                print("(X -", x, ")^2 + (Y -", y, ")^2 =", radius ** 2)
            else:
                print("Radius must be positive.")

        elif choice == "6":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            m = float(input("Enter section ratio m: "))
            n = float(input("Enter section ratio n: "))

            if m >= 0 and n >= 0 and m + n > 0:
                x = (m * x2 + n * x1) / (m + n)
                y = (m * y2 + n * y1) / (m + n)
                print("Internal Section Point =", (x, y))
            else:
                print("Enter valid non-negative ratio values.")

        elif choice == "7":
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            area = abs(
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            ) / 2

            print("Triangle Area =", area)

            if area == 0:
                print("Points are collinear.")

        elif choice == "8":
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            gx = (x1 + x2 + x3) / 3
            gy = (y1 + y2 + y3) / 3

            print("Triangle Centroid =", (gx, gy))

        elif choice == "9":
            print("First line: a1*x + b1*y + c1 = 0")
            a1 = float(input("Enter a1: "))
            b1 = float(input("Enter b1: "))
            c1 = float(input("Enter c1: "))

            print("Second line: a2*x + b2*y + c2 = 0")
            a2 = float(input("Enter a2: "))
            b2 = float(input("Enter b2: "))
            c2 = float(input("Enter c2: "))

            determinant = a1 * b2 - a2 * b1

            if not math.isclose(determinant, 0, abs_tol=1e-10):
                x = (b1 * c2 - b2 * c1) / determinant
                y = (a2 * c1 - a1 * c2) / determinant
                print("Intersection Point =", (x, y))
            elif math.isclose(a1 * c2 - a2 * c1, 0, abs_tol=1e-10) and math.isclose(
                b1 * c2 - b2 * c1, 0, abs_tol=1e-10
            ):
                print("Lines are coincident.")
            else:
                print("Lines are parallel and do not intersect.")

        elif choice == "10":
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            area = abs(
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            ) / 2

            if math.isclose(area, 0, abs_tol=1e-10):
                print("Points are collinear.")
            else:
                print("Points are not collinear.")

        elif choice == "11":
            a = float(input("Enter line coefficient a: "))
            b = float(input("Enter line coefficient b: "))
            c = float(input("Enter line coefficient c: "))
            x = float(input("Enter point x-coordinate: "))
            y = float(input("Enter point y-coordinate: "))

            denominator = math.sqrt(a ** 2 + b ** 2)

            if denominator > 0:
                distance = abs(a * x + b * y + c) / denominator
                print("Perpendicular Distance =", distance)
            else:
                print("Invalid line equation.")

        elif choice == "12":
            print("Exiting Advanced Coordinate Geometry Solver.")
            break

        else:
            print("Invalid choice. Please try again.")

advancedcoordinategeometrysolver()