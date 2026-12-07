import math

def twotangentsconstruction():

    while True:
        print("Two Tangents Construction Simulator :")
        print("1. Generate Circle Information")
        print("2. Find Two Tangent Points")
        print("3. Calculate Tangent Length")
        print("4. Find Tangent Equations")
        print("5. Verify Equal Tangent Lengths")
        print("6. Calculate Angle Between Two Tangents")
        print("7. Verify Tangent Perpendicular to Radius")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))

            if r <= 0:
                print("Radius must be positive.")
            else:
                print("Circle center:", (h, k))
                print("Circle radius:", r)
                print("Circle equation: (x -", h, ")^2 + (y -", k, ")^2 =", r ** 2)

        elif choice == "2":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            d = math.sqrt((px - h) ** 2 + (py - k) ** 2)

            if r <= 0:
                print("Radius must be positive.")
            elif d <= r or math.isclose(d, r):
                print("The point must be outside the circle.")
            else:
                a = px - h
                b = py - k
                factor = r ** 2 / d ** 2
                offset = r * math.sqrt(d ** 2 - r ** 2) / d ** 2

                x1 = h + factor * a - offset * b
                y1 = k + factor * b + offset * a
                x2 = h + factor * a + offset * b
                y2 = k + factor * b - offset * a

                print("First tangent point:", (round(x1, 2), round(y1, 2)))
                print("Second tangent point:", (round(x2, 2), round(y2, 2)))

        elif choice == "3":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            d = math.sqrt((px - h) ** 2 + (py - k) ** 2)

            if r <= 0:
                print("Radius must be positive.")
            elif d <= r or math.isclose(d, r):
                print("The point must be outside the circle.")
            else:
                tangent_length = math.sqrt(d ** 2 - r ** 2)

                print("First tangent length:", round(tangent_length, 2))
                print("Second tangent length:", round(tangent_length, 2))

        elif choice == "4":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            d = math.sqrt((px - h) ** 2 + (py - k) ** 2)

            if r <= 0:
                print("Radius must be positive.")
            elif d <= r or math.isclose(d, r):
                print("The point must be outside the circle.")
            else:
                a = px - h
                b = py - k
                factor = r ** 2 / d ** 2
                offset = r * math.sqrt(d ** 2 - r ** 2) / d ** 2

                x1 = h + factor * a - offset * b
                y1 = k + factor * b + offset * a
                x2 = h + factor * a + offset * b
                y2 = k + factor * b - offset * a

                c1 = -(x1 - h) * x1 - (y1 - k) * y1
                c2 = -(x2 - h) * x2 - (y2 - k) * y2

                print("First tangent equation:")
                print(round(x1 - h, 2), "x +",
                      round(y1 - k, 2), "y +", round(c1, 2), "= 0")

                print("Second tangent equation:")
                print(round(x2 - h, 2), "x +",
                      round(y2 - k, 2), "y +", round(c2, 2), "= 0")

        elif choice == "5":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            d = math.sqrt((px - h) ** 2 + (py - k) ** 2)

            if r <= 0:
                print("Radius must be positive.")
            elif d <= r or math.isclose(d, r):
                print("The point must be outside the circle.")
            else:
                length1 = math.sqrt(d ** 2 - r ** 2)
                length2 = math.sqrt(d ** 2 - r ** 2)

                print("First tangent length:", round(length1, 2))
                print("Second tangent length:", round(length2, 2))

                if math.isclose(length1, length2):
                    print("Both tangent lengths are equal.")
                else:
                    print("Tangent lengths are not equal.")

        elif choice == "6":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            d = math.sqrt((px - h) ** 2 + (py - k) ** 2)

            if r <= 0:
                print("Radius must be positive.")
            elif d <= r or math.isclose(d, r):
                print("The point must be outside the circle.")
            else:
                angle = math.degrees(2 * math.acos(r / d))
                print("Angle between two tangents:", round(angle, 2), "degrees")

        elif choice == "7":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))
            tx = float(input("Enter tangent point X-coordinate: "))
            ty = float(input("Enter tangent point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            elif not math.isclose((tx - h) ** 2 + (ty - k) ** 2, r ** 2):
                print("The tangent point does not lie on the circle.")
            else:
                radius_dx = tx - h
                radius_dy = ty - k
                tangent_dx = px - tx
                tangent_dy = py - ty

                dot_product = radius_dx * tangent_dx + radius_dy * tangent_dy

                if math.isclose(dot_product, 0, abs_tol=1e-9):
                    print("The tangent is perpendicular to the radius.")
                else:
                    print("The line is not a tangent at the given point.")

        elif choice == "8":
            print("Exiting Two Tangents Construction Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

twotangentsconstruction()