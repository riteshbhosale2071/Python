import math

def externalpointtangentcoordinate():

    while True:
        print("External Point Tangent Coordinate Finder :")
        print("1. Find Tangent Points from External Point")
        print("2. Calculate Tangent Length")
        print("3. Find Tangent Equations")
        print("4. Verify External Point")
        print("5. Calculate Distance from Center")
        print("6. Find Both Tangent Coordinates")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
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
                length = math.sqrt(d ** 2 - r ** 2)
                print("Tangent length:", round(length, 2))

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

        elif choice == "4":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            r = float(input("Enter circle radius: "))
            px = float(input("Enter point X-coordinate: "))
            py = float(input("Enter point Y-coordinate: "))

            if r <= 0:
                print("Radius must be positive.")
            else:
                d = math.sqrt((px - h) ** 2 + (py - k) ** 2)

                print("Distance from center:", round(d, 2))

                if d > r and not math.isclose(d, r):
                    print("The point is outside the circle.")
                    print("Two tangents can be drawn.")
                elif math.isclose(d, r):
                    print("The point lies on the circle.")
                    print("Exactly one tangent can be drawn.")
                else:
                    print("The point lies inside the circle.")
                    print("No real tangent can be drawn.")

        elif choice == "5":
            h = float(input("Enter circle center X-coordinate: "))
            k = float(input("Enter circle center Y-coordinate: "))
            px = float(input("Enter external point X-coordinate: "))
            py = float(input("Enter external point Y-coordinate: "))

            distance = math.sqrt((px - h) ** 2 + (py - k) ** 2)

            print("Distance from center to external point:",
                  round(distance, 2))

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
                a = px - h
                b = py - k
                factor = r ** 2 / d ** 2
                offset = r * math.sqrt(d ** 2 - r ** 2) / d ** 2

                x1 = h + factor * a - offset * b
                y1 = k + factor * b + offset * a
                x2 = h + factor * a + offset * b
                y2 = k + factor * b - offset * a

                print("Tangent coordinates:")
                print("Tangent Point 1:", (round(x1, 2), round(y1, 2)))
                print("Tangent Point 2:", (round(x2, 2), round(y2, 2)))

        elif choice == "7":
            print("Exiting External Point Tangent Coordinate Finder.")
            break

        else:
            print("Invalid choice. Please try again.")

externalpointtangentcoordinate()