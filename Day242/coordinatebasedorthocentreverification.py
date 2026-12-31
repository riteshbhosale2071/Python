import math

def coordinatebasedorthocentreverification():

    while True:
        print("\nCoordinate-Based Orthocentre Verification")
        print("1. Calculate Orthocentre Coordinates")
        print("2. Verify Given Orthocentre")
        print("3. Display Equations of Altitudes")
        print("4. Verify Perpendicularity of Altitudes")
        print("5. Determine Position of Orthocentre")
        print("6. Display Complete Orthocentre Details")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Exiting Coordinate-Based Orthocentre Verification.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6"]:
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            determinant = 2 * (
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            )

            if determinant == 0:
                print("Invalid triangle. Points must be distinct and non-collinear.")
                continue

            ox = (
                (x1 ** 2 + y1 ** 2) * (y2 - y3) +
                (x2 ** 2 + y2 ** 2) * (y3 - y1) +
                (x3 ** 2 + y3 ** 2) * (y1 - y2)
            ) / determinant

            oy = (
                (x1 ** 2 + y1 ** 2) * (x3 - x2) +
                (x2 ** 2 + y2 ** 2) * (x1 - x3) +
                (x3 ** 2 + y3 ** 2) * (x2 - x1)
            ) / determinant

            hx = x1 + x2 + x3 - 2 * ox
            hy = y1 + y2 + y3 - 2 * oy

            a1 = x3 - x2
            b1 = y3 - y2
            c1 = -(a1 * x1 + b1 * y1)

            a2 = x3 - x1
            b2 = y3 - y1
            c2 = -(a2 * x2 + b2 * y2)

            a3 = x2 - x1
            b3 = y2 - y1
            c3 = -(a3 * x3 + b3 * y3)

            if choice == "1":
                print("Orthocentre X-coordinate:", round(hx, 2))
                print("Orthocentre Y-coordinate:", round(hy, 2))
                print("Orthocentre:", (round(hx, 2), round(hy, 2)))

            elif choice == "2":
                given_x = float(input("Enter given orthocentre x-coordinate: "))
                given_y = float(input("Enter given orthocentre y-coordinate: "))

                print("Calculated Orthocentre:", (round(hx, 2), round(hy, 2)))

                if (math.isclose(given_x, hx, abs_tol=0.01) and
                    math.isclose(given_y, hy, abs_tol=0.01)):
                    print("Orthocentre Verified!")
                else:
                    print("Given coordinates are not the orthocentre.")

            elif choice == "3":
                print("Altitude from Vertex A:")
                print(f"{a1:.2f}x + ({b1:.2f})y + ({c1:.2f}) = 0")

                print("Altitude from Vertex B:")
                print(f"{a2:.2f}x + ({b2:.2f})y + ({c2:.2f}) = 0")

                print("Altitude from Vertex C:")
                print(f"{a3:.2f}x + ({b3:.2f})y + ({c3:.2f}) = 0")

            elif choice == "4":
                dot_a = (hx - x1) * (x3 - x2) + (hy - y1) * (y3 - y2)
                dot_b = (hx - x2) * (x3 - x1) + (hy - y2) * (y3 - y1)
                dot_c = (hx - x3) * (x2 - x1) + (hy - y3) * (y2 - y1)

                print("Altitude A Dot Product:", round(dot_a, 6))
                print("Altitude B Dot Product:", round(dot_b, 6))
                print("Altitude C Dot Product:", round(dot_c, 6))

                if (math.isclose(dot_a, 0, abs_tol=1e-6) and
                    math.isclose(dot_b, 0, abs_tol=1e-6) and
                    math.isclose(dot_c, 0, abs_tol=1e-6)):
                    print("Orthocentre Property Verified!")
                    print("The orthocentre lies on all three altitudes.")
                else:
                    print("Orthocentre Property Not Verified.")

            elif choice == "5":
                a = (x3 - x2) ** 2 + (y3 - y2) ** 2
                b = (x3 - x1) ** 2 + (y3 - y1) ** 2
                c = (x2 - x1) ** 2 + (y2 - y1) ** 2

                sides = sorted([a, b, c])

                if math.isclose(sides[0] + sides[1], sides[2]):
                    print("Triangle Type: Right-Angled Triangle")
                    print("Orthocentre lies at the right-angle vertex.")

                elif sides[0] + sides[1] > sides[2]:
                    print("Triangle Type: Acute-Angled Triangle")
                    print("Orthocentre lies inside the triangle.")

                else:
                    print("Triangle Type: Obtuse-Angled Triangle")
                    print("Orthocentre lies outside the triangle.")

                print("Orthocentre:", (round(hx, 2), round(hy, 2)))

            elif choice == "6":
                gx = (x1 + x2 + x3) / 3
                gy = (y1 + y2 + y3) / 3

                area = abs(determinant) / 4

                print("\nComplete Orthocentre Details")
                print("Vertex A:", (x1, y1))
                print("Vertex B:", (x2, y2))
                print("Vertex C:", (x3, y3))
                print("Triangle Area:", round(area, 2))
                print("Circumcentre:", (round(ox, 2), round(oy, 2)))
                print("Centroid:", (round(gx, 2), round(gy, 2)))
                print("Orthocentre:", (round(hx, 2), round(hy, 2)))

                print("\nAltitude Equations:")
                print(f"Altitude A: {a1:.2f}x + ({b1:.2f})y + ({c1:.2f}) = 0")
                print(f"Altitude B: {a2:.2f}x + ({b2:.2f})y + ({c2:.2f}) = 0")
                print(f"Altitude C: {a3:.2f}x + ({b3:.2f})y + ({c3:.2f}) = 0")

        else:
            print("Invalid choice. Please try again.")

coordinatebasedorthocentreverification()