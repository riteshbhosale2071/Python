def trianglecircumcentrefinder():
    while True:
        print("\nTriangle Circumcentre Finder:")
        print("1. Find Circumcentre of a Triangle")
        print("2. Calculate Circumradius")
        print("3. Calculate Circumcentre X Coordinate")
        print("4. Calculate Circumcentre Y Coordinate")
        print("5. Display Triangle Vertices and Circumcentre")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) +
                     x3 * (y1 - y2))

            if abs(d) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                a = x1 ** 2 + y1 ** 2
                b = x2 ** 2 + y2 ** 2
                c = x3 ** 2 + y3 ** 2

                ux = (a * (y2 - y3) + b * (y3 - y1) +
                      c * (y1 - y2)) / d

                uy = (a * (x3 - x2) + b * (x1 - x3) +
                      c * (x2 - x1)) / d

                print("Circumcentre: (", round(ux, 4), ",", round(uy, 4), ")")

        elif choice == "2":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) +
                     x3 * (y1 - y2))

            if abs(d) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                a = x1 ** 2 + y1 ** 2
                b = x2 ** 2 + y2 ** 2
                c = x3 ** 2 + y3 ** 2

                ux = (a * (y2 - y3) + b * (y3 - y1) +
                      c * (y1 - y2)) / d

                uy = (a * (x3 - x2) + b * (x1 - x3) +
                      c * (x2 - x1)) / d

                radius = ((ux - x1) ** 2 + (uy - y1) ** 2) ** 0.5

                print("Circumradius:", round(radius, 4))

        elif choice == "3":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) +
                     x3 * (y1 - y2))

            if abs(d) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                a = x1 ** 2 + y1 ** 2
                b = x2 ** 2 + y2 ** 2
                c = x3 ** 2 + y3 ** 2

                ux = (a * (y2 - y3) + b * (y3 - y1) +
                      c * (y1 - y2)) / d

                print("Circumcentre X Coordinate:", round(ux, 4))

        elif choice == "4":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) +
                     x3 * (y1 - y2))

            if abs(d) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                a = x1 ** 2 + y1 ** 2
                b = x2 ** 2 + y2 ** 2
                c = x3 ** 2 + y3 ** 2

                uy = (a * (x3 - x2) + b * (x1 - x3) +
                      c * (x2 - x1)) / d

                print("Circumcentre Y Coordinate:", round(uy, 4))

        elif choice == "5":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            d = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) +
                     x3 * (y1 - y2))

            if abs(d) < 1e-10:
                print("The points do not form a valid triangle.")
            else:
                a = x1 ** 2 + y1 ** 2
                b = x2 ** 2 + y2 ** 2
                c = x3 ** 2 + y3 ** 2

                ux = (a * (y2 - y3) + b * (y3 - y1) +
                      c * (y1 - y2)) / d

                uy = (a * (x3 - x2) + b * (x1 - x3) +
                      c * (x2 - x1)) / d

                radius = ((ux - x1) ** 2 + (uy - y1) ** 2) ** 0.5

                print("\nTriangle Vertices:")
                print("A =", (x1, y1))
                print("B =", (x2, y2))
                print("C =", (x3, y3))
                print("Circumcentre O =", (round(ux, 4), round(uy, 4)))
                print("Circumradius =", round(radius, 4))

        elif choice == "6":
            print("Exiting Triangle Circumcentre Finder.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglecircumcentrefinder()