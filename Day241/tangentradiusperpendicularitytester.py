import math

def tangentradiusperpendicularitytester():

    while True:
        print("\nTangent-Radius Perpendicularity Tester")
        print("1. Verify Perpendicularity Using Two Angles")
        print("2. Verify Perpendicularity Using Slopes")
        print("3. Verify Perpendicularity Using Coordinates")
        print("4. Generate Tangent Equation at a Circle Point")
        print("5. Verify Tangent Line to a Circle")
        print("6. Calculate Angle Between Radius and Tangent")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius_angle = float(input("Enter radius direction angle in degrees: "))
            tangent_angle = float(input("Enter tangent direction angle in degrees: "))

            difference = abs(radius_angle - tangent_angle) % 180
            angle = min(difference, 180 - difference)

            print("Angle Between Lines:", round(angle, 2), "degrees")

            if math.isclose(angle, 90, abs_tol=0.01):
                print("Result: Radius and tangent directions are perpendicular.")
            else:
                print("Result: Directions are not perpendicular.")

        elif choice == "2":
            radius_slope = float(input("Enter radius line slope: "))
            tangent_slope = float(input("Enter tangent line slope: "))

            product = radius_slope * tangent_slope

            print("Product of Slopes:", round(product, 4))

            if math.isclose(product, -1, abs_tol=1e-5):
                print("Result: Lines are perpendicular.")
            else:
                print("Result: Lines are not perpendicular.")

        elif choice == "3":
            cx = float(input("Enter circle centre X-coordinate: "))
            cy = float(input("Enter circle centre Y-coordinate: "))
            px = float(input("Enter point of tangency X-coordinate: "))
            py = float(input("Enter point of tangency Y-coordinate: "))
            qx = float(input("Enter another point on tangent X-coordinate: "))
            qy = float(input("Enter another point on tangent Y-coordinate: "))

            rx = px - cx
            ry = py - cy
            tx = qx - px
            ty = qy - py

            radius = math.hypot(rx, ry)
            tangent_length = math.hypot(tx, ty)

            if radius > 0 and tangent_length > 0:
                dot_product = rx * tx + ry * ty
                cosine = dot_product / (radius * tangent_length)
                cosine = max(-1, min(1, cosine))
                angle = math.degrees(math.acos(cosine))

                print("Radius:", round(radius, 2))
                print("Dot Product:", round(dot_product, 4))
                print("Angle Between Vectors:", round(angle, 2), "degrees")

                if math.isclose(cosine, 0, abs_tol=1e-5):
                    print("Result: Tangent-Radius Theorem Verified.")
                else:
                    print("Result: Lines are not perpendicular.")
            else:
                print("Radius and line segment must have nonzero length.")

        elif choice == "4":
            cx = float(input("Enter circle centre X-coordinate: "))
            cy = float(input("Enter circle centre Y-coordinate: "))
            px = float(input("Enter point X-coordinate: "))
            py = float(input("Enter point Y-coordinate: "))
            radius = float(input("Enter circle radius: "))

            distance = math.hypot(px - cx, py - cy)

            if radius > 0 and math.isclose(distance, radius, rel_tol=1e-6):
                a = px - cx
                b = py - cy
                c = -(a * px + b * py)

                print("Tangent Equation: ax + by + c = 0")
                print("a =", round(a, 4))
                print("b =", round(b, 4))
                print("c =", round(c, 4))
            else:
                print("The point must lie on a circle with positive radius.")

        elif choice == "5":
            cx = float(input("Enter circle centre X-coordinate: "))
            cy = float(input("Enter circle centre Y-coordinate: "))
            radius = float(input("Enter circle radius: "))

            print("Line equation: ax + by + c = 0")
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))
            c = float(input("Enter constant c: "))

            if radius > 0 and (a != 0 or b != 0):
                distance = abs(a * cx + b * cy + c) / math.hypot(a, b)

                print("Distance from Centre to Line:", round(distance, 4))

                if math.isclose(distance, radius, rel_tol=1e-5):
                    print("Result: The line is tangent to the circle.")
                elif distance < radius:
                    print("Result: The line intersects the circle at two points.")
                else:
                    print("Result: The line does not intersect the circle.")
            else:
                print("Enter a valid radius and line equation.")

        elif choice == "6":
            radius_angle = float(input("Enter radius direction angle: "))
            tangent_angle = float(input("Enter tangent direction angle: "))

            difference = abs(radius_angle - tangent_angle) % 360
            angle = min(difference, 360 - difference)

            print("Angle Between Radius and Tangent:", round(angle, 2), "degrees")

            if math.isclose(angle, 90, abs_tol=0.01):
                print("Result: Perpendicular.")
            else:
                print("Result: Not perpendicular.")

        elif choice == "7":
            print("Exiting Tangent-Radius Perpendicularity Tester.")
            break

        else:
            print("Invalid choice. Please try again.")

tangentradiusperpendicularitytester()