import math

def geometricconstructioncoordinate():

    while True:
        print("\nGeometric Construction Coordinate Engine")
        print("1. Generate Midpoint Coordinates")
        print("2. Generate Perpendicular Bisector")
        print("3. Generate Angle Bisector Coordinates")
        print("4. Divide a Line Segment into Equal Parts")
        print("5. Generate Parallel Line Equation")
        print("6. Generate Perpendicular Line Equation")
        print("7. Reflect a Point Across X-Axis")
        print("8. Reflect a Point Across Y-Axis")
        print("9. Rotate a Point Around Origin")
        print("10. Calculate Distance Between Two Points")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))

            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2

            print("Midpoint Coordinates =", (mx, my))

        elif choice == "2":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))

            if x1 == x2 and y1 == y2:
                print("Cannot construct a perpendicular bisector for identical points.")
            else:
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2
                dx = x2 - x1
                dy = y2 - y1

                print("Midpoint =", (mx, my))
                print("Perpendicular Bisector Equation:")
                print(dx, "(x -", mx, ") +", dy, "(y -", my, ") = 0")

        elif choice == "3":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter vertex x-coordinate: "))
            y2 = float(input("Enter vertex y-coordinate: "))
            x3 = float(input("Enter third point x-coordinate: "))
            y3 = float(input("Enter third point y-coordinate: "))

            a = math.hypot(x1 - x2, y1 - y2)
            b = math.hypot(x3 - x2, y3 - y2)

            if a > 0 and b > 0:
                px = (b * x1 + a * x3) / (a + b)
                py = (b * y1 + a * y3) / (a + b)

                print("Angle Bisector Point =", (px, py))
            else:
                print("Invalid points. Vertex cannot match either endpoint.")

        elif choice == "4":
            x1 = float(input("Enter starting point x-coordinate: "))
            y1 = float(input("Enter starting point y-coordinate: "))
            x2 = float(input("Enter ending point x-coordinate: "))
            y2 = float(input("Enter ending point y-coordinate: "))
            parts = int(input("Enter number of equal parts: "))

            if parts > 0 and (x1 != x2 or y1 != y2):
                for i in range(parts + 1):
                    x = x1 + (x2 - x1) * i / parts
                    y = y1 + (y2 - y1) * i / parts
                    print("Point", i, "=", (x, y))
            else:
                print("Enter valid points and a positive number of parts.")

        elif choice == "5":
            a = float(input("Enter line coefficient a: "))
            b = float(input("Enter line coefficient b: "))
            c = float(input("Enter line coefficient c: "))
            x = float(input("Enter point x-coordinate: "))
            y = float(input("Enter point y-coordinate: "))

            if a != 0 or b != 0:
                new_c = -(a * x + b * y)
                print("Parallel Line Equation:")
                print(a, "x +", b, "y +", new_c, "= 0")
            else:
                print("Invalid original line equation.")

        elif choice == "6":
            a = float(input("Enter original line coefficient a: "))
            b = float(input("Enter original line coefficient b: "))
            c = float(input("Enter original line coefficient c: "))
            x = float(input("Enter point x-coordinate: "))
            y = float(input("Enter point y-coordinate: "))

            if a != 0 or b != 0:
                new_c = -(b * x - a * y)
                print("Perpendicular Line Equation:")
                print(b, "x -", a, "y +", new_c, "= 0")
            else:
                print("Invalid original line equation.")

        elif choice == "7":
            x = float(input("Enter x-coordinate: "))
            y = float(input("Enter y-coordinate: "))

            print("Reflected Point Across X-Axis =", (x, -y))

        elif choice == "8":
            x = float(input("Enter x-coordinate: "))
            y = float(input("Enter y-coordinate: "))

            print("Reflected Point Across Y-Axis =", (-x, y))

        elif choice == "9":
            x = float(input("Enter x-coordinate: "))
            y = float(input("Enter y-coordinate: "))
            angle = float(input("Enter rotation angle in degrees: "))

            radians = math.radians(angle)
            new_x = x * math.cos(radians) - y * math.sin(radians)
            new_y = x * math.sin(radians) + y * math.cos(radians)

            print("Rotated Point =", (new_x, new_y))

        elif choice == "10":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))

            distance = math.hypot(x2 - x1, y2 - y1)
            print("Distance Between Points =", distance)

        elif choice == "11":
            print("Exiting Geometric Construction Coordinate Engine.")
            break

        else:
            print("Invalid choice. Please try again.")

geometricconstructioncoordinate()