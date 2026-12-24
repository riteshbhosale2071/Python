import math

def tangentcirclecoordinateanalyzer():

    while True:
        print("\nTangent Circle Coordinate Analyzer")
        print("1. Generate Tangent Equation at a Point")
        print("2. Check Whether a Line is Tangent")
        print("3. Find Tangent Length from an External Point")
        print("4. Find Points of Tangency")
        print("5. Find Radius from Centre and Tangency Point")
        print("6. Verify Radius-Tangent Perpendicularity")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            h = float(input("Enter centre X-coordinate: "))
            k = float(input("Enter centre Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            x = float(input("Enter tangency point X-coordinate: "))
            y = float(input("Enter tangency point Y-coordinate: "))

            distance = math.hypot(x - h, y - k)

            if r > 0 and math.isclose(distance, r, rel_tol=1e-6):
                a = x - h
                b = y - k
                c = -(a * x + b * y)

                print("Tangent Equation:")
                print(f"{a:.4f}x + ({b:.4f})y + ({c:.4f}) = 0")
            else:
                print("Enter a positive radius and a point on the circle.")

        elif choice == "2":
            h = float(input("Enter centre X-coordinate: "))
            k = float(input("Enter centre Y-coordinate: "))
            r = float(input("Enter circle radius: "))

            print("Line equation: ax + by + c = 0")
            a = float(input("Enter a: "))
            b = float(input("Enter b: "))
            c = float(input("Enter c: "))

            if r > 0 and (a != 0 or b != 0):
                distance = abs(a * h + b * k + c) / math.hypot(a, b)

                print("Distance from Centre to Line:", round(distance, 4))

                if math.isclose(distance, r, rel_tol=1e-6):
                    print("Result: The line is tangent to the circle.")
                elif distance < r:
                    print("Result: The line intersects the circle twice.")
                else:
                    print("Result: The line does not intersect the circle.")
            else:
                print("Enter a positive radius and a valid line equation.")

        elif choice == "3":
            h = float(input("Enter centre X-coordinate: "))
            k = float(input("Enter centre Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            distance = math.hypot(px - h, py - k)

            if r > 0 and distance > r:
                tangent = math.sqrt((distance - r) * (distance + r))

                print("Distance from Centre:", round(distance, 4))
                print("First Tangent Length:", round(tangent, 4))
                print("Second Tangent Length:", round(tangent, 4))
            else:
                print("The point must be outside a circle of positive radius.")

        elif choice == "4":
            h = float(input("Enter centre X-coordinate: "))
            k = float(input("Enter centre Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            dx = px - h
            dy = py - k
            distance = math.hypot(dx, dy)

            if r <= 0:
                print("Radius must be positive.")

            elif math.isclose(distance, r, rel_tol=1e-9):
                print("Point of Tangency:", (px, py))

            elif distance < r:
                print("No real tangent points. The point is inside the circle.")

            else:
                factor = (r / distance) ** 2
                offset = r * math.sqrt(1 - factor) / distance

                x1 = h + factor * dx - offset * dy
                y1 = k + factor * dy + offset * dx

                x2 = h + factor * dx + offset * dy
                y2 = k + factor * dy - offset * dx

                print("First Tangency Point:", (round(x1, 4), round(y1, 4)))
                print("Second Tangency Point:", (round(x2, 4), round(y2, 4)))

        elif choice == "5":
            h = float(input("Enter centre X-coordinate: "))
            k = float(input("Enter centre Y-coordinate: "))
            x = float(input("Enter circle point X-coordinate: "))
            y = float(input("Enter circle point Y-coordinate: "))

            radius = math.hypot(x - h, y - k)

            if radius > 0:
                print("Circle Radius:", round(radius, 4))
                print("Circle Diameter:", round(2 * radius, 4))
                print("Circle Area:", round(math.pi * radius ** 2, 4))
            else:
                print("The circle point cannot be the centre.")

        elif choice == "6":
            h = float(input("Enter centre X-coordinate: "))
            k = float(input("Enter centre Y-coordinate: "))
            x = float(input("Enter tangency point X-coordinate: "))
            y = float(input("Enter tangency point Y-coordinate: "))
            qx = float(input("Enter another point on the proposed tangent X: "))
            qy = float(input("Enter another point on the proposed tangent Y: "))

            rx = x - h
            ry = y - k
            tx = qx - x
            ty = qy - y

            radius = math.hypot(rx, ry)
            length = math.hypot(tx, ty)

            if radius > 0 and length > 0:
                cosine = (rx / radius) * (tx / length)
                cosine += (ry / radius) * (ty / length)
                cosine = max(-1, min(1, cosine))

                angle = math.degrees(math.acos(cosine))

                print("Radius:", round(radius, 4))
                print("Angle Between Radius and Line:", round(angle, 4))

                if math.isclose(cosine, 0, abs_tol=1e-6):
                    print("Result: The line is perpendicular to the radius.")
                    print("The line is tangent at the given point.")
                else:
                    print("Result: The line is not tangent at the given point.")
            else:
                print("Enter distinct points to define the radius and line.")

        elif choice == "7":
            print("Exiting Tangent Circle Coordinate Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

tangentcirclecoordinateanalyzer()