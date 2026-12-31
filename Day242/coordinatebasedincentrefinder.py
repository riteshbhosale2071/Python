def coordinatebasedincentrefinder():
    import math

    while True:
        print("\nCoordinate-Based Incentre Finder")
        print("1. Calculate Incentre Coordinates")
        print("2. Calculate Inradius")
        print("3. Generate Incircle Equation")
        print("4. Calculate Distance from Incentre to Vertices")
        print("5. Verify Incentre Property")
        print("6. Display Complete Incentre Details")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Exiting Coordinate-Based Incentre Finder.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6"]:
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            a = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)
            b = math.sqrt((x3 - x1) ** 2 + (y3 - y1) ** 2)
            c = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

            area = abs(
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            ) / 2

            if a == 0 or b == 0 or c == 0 or area == 0:
                print("Invalid triangle. Points must be distinct and non-collinear.")
                continue

            perimeter = a + b + c
            s = perimeter / 2

            ix = (a * x1 + b * x2 + c * x3) / perimeter
            iy = (a * y1 + b * y2 + c * y3) / perimeter

            radius = area / s

            if choice == "1":
                print("Incentre X-coordinate:", round(ix, 2))
                print("Incentre Y-coordinate:", round(iy, 2))
                print("Incentre:", (round(ix, 2), round(iy, 2)))

            elif choice == "2":
                print("Triangle Area:", round(area, 2))
                print("Semi-perimeter:", round(s, 2))
                print("Inradius:", round(radius, 2))

            elif choice == "3":
                print("Incircle Equation:")
                print(f"(x - ({ix:.4f}))^2 + (y - ({iy:.4f}))^2 = {radius ** 2:.4f}")

            elif choice == "4":
                distance_a = math.sqrt((ix - x1) ** 2 + (iy - y1) ** 2)
                distance_b = math.sqrt((ix - x2) ** 2 + (iy - y2) ** 2)
                distance_c = math.sqrt((ix - x3) ** 2 + (iy - y3) ** 2)

                print("Distance from Incentre to A:", round(distance_a, 2))
                print("Distance from Incentre to B:", round(distance_b, 2))
                print("Distance from Incentre to C:", round(distance_c, 2))

            elif choice == "5":
                distance_ab = abs(
                    (y2 - y1) * ix +
                    (x1 - x2) * iy +
                    x2 * y1 - x1 * y2
                ) / c

                distance_bc = abs(
                    (y3 - y2) * ix +
                    (x2 - x3) * iy +
                    x3 * y2 - x2 * y3
                ) / a

                distance_ca = abs(
                    (y1 - y3) * ix +
                    (x3 - x1) * iy +
                    x1 * y3 - x3 * y1
                ) / b

                print("Distance from Incentre to AB:", round(distance_ab, 2))
                print("Distance from Incentre to BC:", round(distance_bc, 2))
                print("Distance from Incentre to CA:", round(distance_ca, 2))

                if (math.isclose(distance_ab, radius, abs_tol=1e-6) and
                    math.isclose(distance_bc, radius, abs_tol=1e-6) and
                    math.isclose(distance_ca, radius, abs_tol=1e-6)):
                    print("Incentre Property Verified!")
                    print("The incentre is equidistant from all three sides.")
                else:
                    print("Incentre Property Not Verified.")

            elif choice == "6":
                print("\nComplete Incentre Details")
                print("Side AB:", round(c, 2))
                print("Side BC:", round(a, 2))
                print("Side CA:", round(b, 2))
                print("Perimeter:", round(perimeter, 2))
                print("Semi-perimeter:", round(s, 2))
                print("Triangle Area:", round(area, 2))
                print("Incentre:", (round(ix, 2), round(iy, 2)))
                print("Inradius:", round(radius, 2))
                print("Incircle Area:", round(math.pi * radius ** 2, 2))
                print("Incircle Circumference:", round(2 * math.pi * radius, 2))
                print("Incircle Equation:")
                print(f"(x - ({ix:.4f}))^2 + (y - ({iy:.4f}))^2 = {radius ** 2:.4f}")

        else:
            print("Invalid choice. Please try again.")

coordinatebasedincentrefinder()