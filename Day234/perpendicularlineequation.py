def perpendicularlineequation():
    while True:
        print("\nPerpendicular Line Equation Generator:")
        print("1. Generate Perpendicular Line Using Slope and Point")
        print("2. Generate Perpendicular Line Using General Equation")
        print("3. Generate Perpendicular Line Using Two Points")
        print("4. Generate Multiple Perpendicular Lines")
        print("5. Check Whether Two Lines are Perpendicular")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            m = float(input("Enter original line slope: "))
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))

            if m == 0:
                print("Perpendicular Line Equation: x =", x)
            else:
                perpendicular_slope = -1 / m
                c = y - perpendicular_slope * x

                print("Perpendicular Slope:", perpendicular_slope)
                print("Perpendicular Line Equation: y =",
                      perpendicular_slope, "x +", round(c, 4))

        elif choice == "2":
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))
            c = float(input("Enter constant c: "))
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))

            if a == 0 and b == 0:
                print("Invalid line equation.")
            else:
                # The original line is ax + by + c = 0.
                # A perpendicular line has direction (a, b).
                d = -(a * x + b * y)

                print("Perpendicular Line Equation:")
                print(a, "x +", b, "y +", round(d, 4), "= 0")

        elif choice == "3":
            x1 = float(input("Enter first point x1: "))
            y1 = float(input("Enter first point y1: "))
            x2 = float(input("Enter second point x2: "))
            y2 = float(input("Enter second point y2: "))

            if x1 == x2 and y1 == y2:
                print("Two distinct points are required.")
            else:
                dx = x2 - x1
                dy = y2 - y1

                if dy == 0:
                    print("Perpendicular Line Equation: x =", x1)
                elif dx == 0:
                    print("Perpendicular Line Equation: y =", y1)
                else:
                    m = -dx / dy
                    c = y1 - m * x1

                    print("Perpendicular Slope:", m)
                    print("Perpendicular Line Equation: y =",
                          round(m, 4), "x +", round(c, 4))

        elif choice == "4":
            m = float(input("Enter original line slope: "))
            n = int(input("Enter number of perpendicular lines: "))

            if n <= 0:
                print("Enter a positive number of lines.")
            else:
                if m == 0:
                    print("All perpendicular lines are vertical.")
                    for i in range(n):
                        x = float(input("Enter x coordinate for line " + str(i + 1) + ": "))
                        print("Line", i + 1, ": x =", x)
                else:
                    perpendicular_slope = -1 / m

                    for i in range(n):
                        x = float(input("Enter point x for line " + str(i + 1) + ": "))
                        y = float(input("Enter point y for line " + str(i + 1) + ": "))

                        c = y - perpendicular_slope * x

                        print("Line", i + 1, ": y =",
                              round(perpendicular_slope, 4), "x +", round(c, 4))

        elif choice == "5":
            a1 = float(input("Enter first line coefficient a1: "))
            b1 = float(input("Enter first line coefficient b1: "))
            c1 = float(input("Enter first line constant c1: "))

            a2 = float(input("Enter second line coefficient a2: "))
            b2 = float(input("Enter second line coefficient b2: "))
            c2 = float(input("Enter second line constant c2: "))

            if (a1 == 0 and b1 == 0) or (a2 == 0 and b2 == 0):
                print("Invalid line equation.")
            elif abs(a1 * a2 + b1 * b2) < 1e-9:
                print("The lines are perpendicular.")
            else:
                print("The lines are not perpendicular.")

        elif choice == "6":
            print("Exiting Perpendicular Line Equation Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

perpendicularlineequation()