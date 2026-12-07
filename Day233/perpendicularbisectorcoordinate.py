import math

def perpendicularbisectorcoordinate():

    while True:
        print("Perpendicular Bisector Coordinate Generator :")
        print("1. Generate Midpoint of Line Segment")
        print("2. Calculate Slope of Line Segment")
        print("3. Calculate Perpendicular Bisector Slope")
        print("4. Find Perpendicular Bisector Equation")
        print("5. Find Y-intercept of Perpendicular Bisector")
        print("6. Find X-intercept of Perpendicular Bisector")
        print("7. Verify Point Lies on Perpendicular Bisector")
        print("8. Verify Perpendicular Bisector")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Both points are identical.")
            else:
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2

                print("Midpoint:", (round(mx, 2), round(my, 2)))

        elif choice == "2":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Slope cannot be calculated for identical points.")
            elif math.isclose(x1, x2):
                print("Slope is undefined (vertical line).")
            else:
                slope = (y2 - y1) / (x2 - x1)
                print("Line segment slope:", round(slope, 2))

        elif choice == "3":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Perpendicular bisector cannot be determined.")
            elif math.isclose(y1, y2):
                print("Perpendicular bisector slope is undefined (vertical line).")
            elif math.isclose(x1, x2):
                print("Perpendicular bisector slope is 0 (horizontal line).")
            else:
                slope = (y2 - y1) / (x2 - x1)
                perpendicular_slope = -1 / slope

                print("Original slope:", round(slope, 2))
                print("Perpendicular bisector slope:",
                      round(perpendicular_slope, 2))

        elif choice == "4":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Perpendicular bisector cannot be determined.")
            else:
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2

                a = x2 - x1
                b = y2 - y1
                c = -(a * mx + b * my)

                print("Midpoint:", (round(mx, 2), round(my, 2)))
                print("Perpendicular bisector equation:")
                print(round(a, 2), "x +", round(b, 2),
                      "y +", round(c, 2), "= 0")

        elif choice == "5":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Perpendicular bisector cannot be determined.")
            elif math.isclose(y1, y2):
                mx = (x1 + x2) / 2
                print("Perpendicular bisector is vertical.")
                print("Equation: x =", round(mx, 2))
                print("Y-intercept does not exist.")
            elif math.isclose(x1, x2):
                my = (y1 + y2) / 2
                print("Perpendicular bisector is horizontal.")
                print("Y-intercept:", round(my, 2))
            else:
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2
                slope = -(x2 - x1) / (y2 - y1)
                intercept = my - slope * mx

                print("Y-intercept:", round(intercept, 2))

        elif choice == "6":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Perpendicular bisector cannot be determined.")
            elif math.isclose(y1, y2):
                mx = (x1 + x2) / 2
                print("Perpendicular bisector is vertical.")
                print("X-intercept:", round(mx, 2))
            elif math.isclose(x1, x2):
                my = (y1 + y2) / 2
                print("Perpendicular bisector is horizontal.")
                print("X-intercept does not exist.")
            else:
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2
                slope = -(x2 - x1) / (y2 - y1)
                intercept = my - slope * mx

                if math.isclose(slope, 0):
                    print("Perpendicular bisector is horizontal.")
                    print("X-intercept does not exist.")
                else:
                    x_intercept = -intercept / slope
                    print("X-intercept:", round(x_intercept, 2))

        elif choice == "7":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))
            px = float(input("Enter test point X-coordinate: "))
            py = float(input("Enter test point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Perpendicular bisector cannot be determined.")
            else:
                d1 = math.sqrt((px - x1) ** 2 + (py - y1) ** 2)
                d2 = math.sqrt((px - x2) ** 2 + (py - y2) ** 2)

                print("Distance from first point:", round(d1, 2))
                print("Distance from second point:", round(d2, 2))

                if math.isclose(d1, d2):
                    print("The point lies on the perpendicular bisector.")
                else:
                    print("The point does not lie on the perpendicular bisector.")

        elif choice == "8":
            x1 = float(input("Enter first point X-coordinate: "))
            y1 = float(input("Enter first point Y-coordinate: "))
            x2 = float(input("Enter second point X-coordinate: "))
            y2 = float(input("Enter second point Y-coordinate: "))
            px = float(input("Enter test point X-coordinate: "))
            py = float(input("Enter test point Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Two distinct points are required.")
            else:
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2

                midpoint_check = math.isclose(px, mx) and math.isclose(py, my)

                dot_product = ((x2 - x1) * (py - my) -
                               (y2 - y1) * (px - mx))

                if midpoint_check:
                    print("The test point is the midpoint of the segment.")
                elif math.isclose(dot_product, 0, abs_tol=1e-9):
                    print("The test point lies on the perpendicular bisector.")
                else:
                    print("The test point does not lie on the perpendicular bisector.")

        elif choice == "9":
            print("Exiting Perpendicular Bisector Coordinate Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

perpendicularbisectorcoordinate()