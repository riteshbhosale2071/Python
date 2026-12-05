def tangentatacirclepoint():
    import math

    while True:
        print("Tangent at a Circle Point Generator :")
        print("1. Generate Circle Information")
        print("2. Find Tangent Equation at a Point")
        print("3. Calculate Tangent Slope")
        print("4. Find Tangent Line Intercepts")
        print("5. Verify Point Lies on Circle")
        print("6. Verify Tangent Perpendicular to Radius")
        print("7. Calculate Tangent Length from External Point")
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
            x = float(input("Enter tangent point X-coordinate: "))
            y = float(input("Enter tangent point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            elif not math.isclose((x - h) ** 2 + (y - k) ** 2, r ** 2):
                print("The given point does not lie on the circle.")
            else:
                a = x - h
                b = y - k
                c = -(a * x + b * y)

                print("Tangent equation:")
                print(round(a, 2), "x +", round(b, 2), "y +", round(c, 2), "= 0")

        elif choice == "3":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            x = float(input("Enter tangent point X-coordinate: "))
            y = float(input("Enter tangent point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            elif not math.isclose((x - h) ** 2 + (y - k) ** 2, r ** 2):
                print("The given point does not lie on the circle.")
            elif math.isclose(y, k):
                print("Tangent slope is undefined (vertical tangent).")
            elif math.isclose(x, h):
                print("Tangent slope is 0 (horizontal tangent).")
            else:
                slope = -(x - h) / (y - k)
                print("Tangent slope:", round(slope, 2))

        elif choice == "4":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            x = float(input("Enter tangent point X-coordinate: "))
            y = float(input("Enter tangent point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            elif not math.isclose((x - h) ** 2 + (y - k) ** 2, r ** 2):
                print("The given point does not lie on the circle.")
            else:
                a = x - h
                b = y - k
                c = -(a * x + b * y)

                print("Tangent equation:")
                print(round(a, 2), "x +", round(b, 2), "y +", round(c, 2), "= 0")

                if not math.isclose(a, 0):
                    x_intercept = -c / a
                    print("X-intercept:", round(x_intercept, 2))
                else:
                    print("Tangent has no X-intercept.")

                if not math.isclose(b, 0):
                    y_intercept = -c / b
                    print("Y-intercept:", round(y_intercept, 2))
                else:
                    print("Tangent has no Y-intercept.")

        elif choice == "5":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            x = float(input("Enter point X-coordinate: "))
            y = float(input("Enter point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            else:
                distance = math.sqrt((x - h) ** 2 + (y - k) ** 2)

                print("Distance from center:", round(distance, 2))

                if math.isclose(distance, r):
                    print("The point lies on the circle.")
                elif distance < r:
                    print("The point lies inside the circle.")
                else:
                    print("The point lies outside the circle.")

        elif choice == "6":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            x = float(input("Enter tangent point X-coordinate: "))
            y = float(input("Enter tangent point Y-coordinate: "))
            tx = float(input("Enter another point X-coordinate on tangent: "))
            ty = float(input("Enter another point Y-coordinate on tangent: "))

            if r <= 0:
                print("Radius must be positive.")
            elif not math.isclose((x - h) ** 2 + (y - k) ** 2, r ** 2):
                print("The given point does not lie on the circle.")
            elif math.isclose(x, tx) and math.isclose(y, ty):
                print("Choose a different point on the tangent.")
            else:
                radius_dx = x - h
                radius_dy = y - k
                tangent_dx = tx - x
                tangent_dy = ty - y

                dot_product = radius_dx * tangent_dx + radius_dy * tangent_dy

                if math.isclose(dot_product, 0, abs_tol=1e-9):
                    print("Tangent is perpendicular to the radius.")
                else:
                    print("The given line is not perpendicular to the radius.")

        elif choice == "7":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            x = float(input("Enter external point X-coordinate: "))
            y = float(input("Enter external point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            else:
                distance = math.sqrt((x - h) ** 2 + (y - k) ** 2)

                if distance <= r or math.isclose(distance, r):
                    print("The point must be outside the circle.")
                else:
                    tangent_length = math.sqrt(distance ** 2 - r ** 2)
                    print("Tangent length:", round(tangent_length, 2))

        elif choice == "8":
            print("Exiting Tangent at a Circle Point Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

tangentatacirclepoint()