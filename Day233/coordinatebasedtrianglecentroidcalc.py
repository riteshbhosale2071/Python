def coordinatebasedtrianglecentroidcalc():
    while True:
        print("\nCoordinate-Based Triangle Centroid Calculator:")
        print("1. Calculate Triangle Centroid")
        print("2. Calculate Centroid X Coordinate")
        print("3. Calculate Centroid Y Coordinate")
        print("4. Display Triangle Vertices and Centroid")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            if area == 0:
                print("The given points do not form a valid triangle.")
            else:
                gx = (x1 + x2 + x3) / 3
                gy = (y1 + y2 + y3) / 3

                print("Centroid: (", round(gx, 4), ",", round(gy, 4), ")")

        elif choice == "2":
            x1 = float(input("Enter x1: "))
            x2 = float(input("Enter x2: "))
            x3 = float(input("Enter x3: "))

            gx = (x1 + x2 + x3) / 3
            print("Centroid X Coordinate:", round(gx, 4))

        elif choice == "3":
            y1 = float(input("Enter y1: "))
            y2 = float(input("Enter y2: "))
            y3 = float(input("Enter y3: "))

            gy = (y1 + y2 + y3) / 3
            print("Centroid Y Coordinate:", round(gy, 4))

        elif choice == "4":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            if area == 0:
                print("The given points do not form a valid triangle.")
            else:
                gx = (x1 + x2 + x3) / 3
                gy = (y1 + y2 + y3) / 3

                print("\nTriangle Vertices:")
                print("A =", (x1, y1))
                print("B =", (x2, y2))
                print("C =", (x3, y3))
                print("Centroid G =", (round(gx, 4), round(gy, 4)))

        elif choice == "5":
            print("Exiting Coordinate-Based Triangle Centroid Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

coordinatebasedtrianglecentroidcalc()