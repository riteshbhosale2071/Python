import math

def triangleeulerlineanalyzer():

    while True:
        print("\nTriangle Euler Line Analyzer")
        print("1. Calculate Triangle Centres")
        print("2. Generate Euler Line Equation")
        print("3. Verify Collinearity of Triangle Centres")
        print("4. Calculate Distances Between Triangle Centres")
        print("5. Verify Euler Line Distance Ratio")
        print("6. Calculate Nine-Point Circle Centre")
        print("7. Display Complete Euler Line Details")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "8":
            print("Exiting Triangle Euler Line Analyzer.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6", "7"]:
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

            # Calculate circumcentre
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

            # Calculate centroid
            gx = (x1 + x2 + x3) / 3
            gy = (y1 + y2 + y3) / 3

            # Calculate orthocentre
            hx = x1 + x2 + x3 - 2 * ox
            hy = y1 + y2 + y3 - 2 * oy

            # Calculate distances between centres
            og = math.hypot(gx - ox, gy - oy)
            gh = math.hypot(hx - gx, hy - gy)
            oh = math.hypot(hx - ox, hy - oy)

            # Calculate nine-point circle centre
            nx = (ox + hx) / 2
            ny = (oy + hy) / 2

            circumradius = math.hypot(x1 - ox, y1 - oy)
            nine_point_radius = circumradius / 2

            # Calculate Euler line coefficients
            a = hy - oy
            b = ox - hx
            c = -(a * ox + b * oy)

            coincident = math.isclose(oh, 0, abs_tol=1e-9)

            if choice == "1":
                print("Circumcentre (O):", (round(ox, 2), round(oy, 2)))
                print("Centroid (G):", (round(gx, 2), round(gy, 2)))
                print("Orthocentre (H):", (round(hx, 2), round(hy, 2)))

            elif choice == "2":
                if coincident:
                    print("All three centres coincide.")
                    print("There is no unique Euler line.")
                else:
                    print("Euler Line Equation:")
                    print(f"{a:.4f}x + ({b:.4f})y + ({c:.4f}) = 0")

            elif choice == "3":
                if coincident:
                    print("All three centres coincide.")
                else:
                    cross_product = (
                        (gx - ox) * (hy - oy) -
                        (gy - oy) * (hx - ox)
                    )

                    print("Cross Product:", round(cross_product, 6))

                    if math.isclose(cross_product, 0, abs_tol=1e-6):
                        print("Euler Line Property Verified!")
                        print("Circumcentre, centroid and orthocentre are collinear.")
                    else:
                        print("Collinearity Not Verified.")

            elif choice == "4":
                print("Circumcentre to Centroid (OG):", round(og, 4))
                print("Centroid to Orthocentre (GH):", round(gh, 4))
                print("Circumcentre to Orthocentre (OH):", round(oh, 4))

            elif choice == "5":
                if coincident:
                    print("All three centres coincide.")
                    print("Distance ratio is undefined.")
                else:
                    print("Distance OG:", round(og, 4))
                    print("Distance GH:", round(gh, 4))
                    print("Distance OH:", round(oh, 4))

                    if (math.isclose(gh, 2 * og, abs_tol=1e-6) and
                        math.isclose(oh, 3 * og, abs_tol=1e-6)):
                        print("Euler Line Distance Ratio Verified!")
                        print("OG : GH : OH = 1 : 2 : 3")
                    else:
                        print("Euler Line Distance Ratio Not Verified.")

            elif choice == "6":
                print("Nine-Point Circle Centre:", (round(nx, 2), round(ny, 2)))
                print("Circumradius:", round(circumradius, 2))
                print("Nine-Point Circle Radius:", round(nine_point_radius, 2))

                print("Nine-Point Circle Equation:")
                print(
                    f"(x - ({nx:.4f}))^2 + "
                    f"(y - ({ny:.4f}))^2 = {nine_point_radius ** 2:.4f}"
                )

            elif choice == "7":
                print("\nComplete Euler Line Details")
                print("Vertex A:", (x1, y1))
                print("Vertex B:", (x2, y2))
                print("Vertex C:", (x3, y3))
                print("Triangle Area:", round(abs(determinant) / 4, 2))

                print("Circumcentre (O):", (round(ox, 2), round(oy, 2)))
                print("Centroid (G):", (round(gx, 2), round(gy, 2)))
                print("Orthocentre (H):", (round(hx, 2), round(hy, 2)))
                print("Nine-Point Centre (N):", (round(nx, 2), round(ny, 2)))

                print("Distance OG:", round(og, 4))
                print("Distance GH:", round(gh, 4))
                print("Distance OH:", round(oh, 4))
                print("Circumradius:", round(circumradius, 2))
                print("Nine-Point Circle Radius:", round(nine_point_radius, 2))

                if coincident:
                    print("All three centres coincide.")
                    print("No unique Euler line exists.")
                else:
                    print("Euler Line Equation:")
                    print(f"{a:.4f}x + ({b:.4f})y + ({c:.4f}) = 0")

                    if (math.isclose(gh, 2 * og, abs_tol=1e-6) and
                        math.isclose(oh, 3 * og, abs_tol=1e-6)):
                        print("Euler Line Ratio: 1 : 2 : 3")
                        print("Euler Line Property Verified!")
                    else:
                        print("Euler Line Property Not Verified.")

        else:
            print("Invalid choice. Please try again.")

triangleeulerlineanalyzer()