def triangleorthocentrefinder():
    while True:
        print("\nTriangle Orthocentre Finder:")
        print("1. Find Orthocentre of a Triangle")
        print("2. Calculate Orthocentre X Coordinate")
        print("3. Calculate Orthocentre Y Coordinate")
        print("4. Check Whether Triangle is Right-Angled")
        print("5. Display Triangle Vertices and Orthocentre")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            determinant = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

            if abs(determinant) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                if abs(y3 - y2) < 1e-10:
                    hx = x1
                    hy = y1 + (x3 - x1) * (x3 - x2) / (y3 - y2) if abs(y3 - y2) > 1e-10 else None

                    if hy is None:
                        hy = y1 + (x1 - x2) * (x3 - x1) / (y3 - y1)
                else:
                    slope_bc = (y3 - y2) / (x3 - x2) if abs(x3 - x2) > 1e-10 else None

                    if slope_bc is None:
                        hx = x1
                    else:
                        slope_altitude_a = -1 / slope_bc
                        slope_ac = (y3 - y1) / (x3 - x1) if abs(x3 - x1) > 1e-10 else None

                        if slope_ac is None:
                            hx = x2
                            hy = y2 + slope_altitude_a * (hx - x2)
                        else:
                            slope_altitude_b = -1 / slope_ac
                            hx = (y2 - y1 + slope_altitude_a * x1 -
                                  slope_altitude_b * x2) / (slope_altitude_a - slope_altitude_b)
                            hy = y1 + slope_altitude_a * (hx - x1)

                print("Orthocentre:", (round(hx, 4), round(hy, 4)))

        elif choice == "2":
            print("Enter the coordinates of all three vertices:")
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            determinant = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

            if abs(determinant) < 1e-10:
                print("The points do not form a valid triangle.")
            elif abs(y3 - y2) < 1e-10:
                print("Orthocentre X Coordinate:", x1)
            else:
                slope_bc = (y3 - y2) / (x3 - x2) if abs(x3 - x2) > 1e-10 else None

                if slope_bc is None:
                    print("Orthocentre X Coordinate:", x1)
                else:
                    slope_ac = (y3 - y1) / (x3 - x1) if abs(x3 - x1) > 1e-10 else None

                    if slope_ac is None:
                        print("Orthocentre X Coordinate:", x2)
                    else:
                        m1 = -1 / slope_bc
                        m2 = -1 / slope_ac
                        hx = (y2 - y1 + m1 * x1 - m2 * x2) / (m1 - m2)
                        print("Orthocentre X Coordinate:", round(hx, 4))

        elif choice == "3":
            print("Enter the coordinates of all three vertices:")
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            determinant = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

            if abs(determinant) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                if abs(x3 - x2) < 1e-10:
                    hx = x1
                    hy = y2
                elif abs(x3 - x1) < 1e-10:
                    hx = x2
                    hy = y1
                else:
                    m1 = (y3 - y2) / (x3 - x2)
                    m2 = (y3 - y1) / (x3 - x1)

                    if abs(m1) < 1e-10:
                        hy = y1
                    else:
                        altitude_slope = -1 / m1
                        hx = (y2 - y1 + altitude_slope * x1 -
                              (-1 / m2) * x2) / (altitude_slope - (-1 / m2))
                        hy = y1 + altitude_slope * (hx - x1)

                print("Orthocentre Y Coordinate:", round(hy, 4))

        elif choice == "4":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            a = (x2 - x3) ** 2 + (y2 - y3) ** 2
            b = (x1 - x3) ** 2 + (y1 - y3) ** 2
            c = (x1 - x2) ** 2 + (y1 - y2) ** 2

            if abs(a + b - c) < 1e-9 or abs(a + c - b) < 1e-9 or abs(b + c - a) < 1e-9:
                print("The triangle is right-angled.")
                print("Orthocentre is at the right-angle vertex.")
            else:
                print("The triangle is not right-angled.")

        elif choice == "5":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            determinant = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)

            if abs(determinant) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                # Calculate orthocentre using vector geometry.
                ux = x2 - x1
                uy = y2 - y1
                vx = x3 - x1
                vy = y3 - y1

                dot = ux * vx + uy * vy
                cross = ux * vy - uy * vx

                factor = dot / (cross * cross)
                hx = x1 + factor * (vy * (ux * vx + uy * vy) - uy * (vx * vx + vy * vy))
                hy = y1 + factor * (ux * (vx * vx + vy * vy) - vx * (ux * vx + uy * vy))

                print("Triangle Vertices:")
                print("A =", (x1, y1))
                print("B =", (x2, y2))
                print("C =", (x3, y3))
                print("Orthocentre H =", (round(hx, 4), round(hy, 4)))

        elif choice == "6":
            print("Exiting Triangle Orthocentre Finder.")
            break

        else:
            print("Invalid choice. Please try again.")

triangleorthocentrefinder()