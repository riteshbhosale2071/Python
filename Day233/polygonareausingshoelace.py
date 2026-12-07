def polygonareausingshoelace():
    while True:
        print("\nPolygon Area using Shoelace Formula:")
        print("1. Calculate Polygon Area")
        print("2. Display Shoelace Formula Calculation")
        print("3. Check Clockwise or Anticlockwise Order")
        print("4. Calculate Area of Triangle")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            n = int(input("Enter number of vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            points = []

            for i in range(n):
                x = float(input("Enter x coordinate of vertex " + str(i + 1) + ": "))
                y = float(input("Enter y coordinate of vertex " + str(i + 1) + ": "))
                points.append((x, y))

            sum1 = 0
            sum2 = 0

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]

                sum1 += x1 * y2
                sum2 += y1 * x2

            area = abs(sum1 - sum2) / 2

            print("Polygon Area:", round(area, 4), "square units")

        elif choice == "2":
            n = int(input("Enter number of vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            points = []

            for i in range(n):
                x = float(input("Enter x coordinate of vertex " + str(i + 1) + ": "))
                y = float(input("Enter y coordinate of vertex " + str(i + 1) + ": "))
                points.append((x, y))

            sum1 = 0
            sum2 = 0

            print("\nShoelace Calculation:")

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]

                product1 = x1 * y2
                product2 = y1 * x2

                sum1 += product1
                sum2 += product2

                print(x1, "*", y2, "=", product1)
                print(y1, "*", x2, "=", product2)

            area = abs(sum1 - sum2) / 2

            print("Sum of First Products:", sum1)
            print("Sum of Second Products:", sum2)
            print("Polygon Area:", round(area, 4), "square units")

        elif choice == "3":
            n = int(input("Enter number of vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            points = []

            for i in range(n):
                x = float(input("Enter x coordinate of vertex " + str(i + 1) + ": "))
                y = float(input("Enter y coordinate of vertex " + str(i + 1) + ": "))
                points.append((x, y))

            signed_area = 0

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]

                signed_area += x1 * y2 - y1 * x2

            if signed_area > 0:
                print("Vertices are arranged in Anticlockwise order.")
            elif signed_area < 0:
                print("Vertices are arranged in Clockwise order.")
            else:
                print("Area is zero. Check the coordinates.")

        elif choice == "4":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            print("Triangle Area:", round(area, 4), "square units")

        elif choice == "5":
            print("Exiting Polygon Area using Shoelace Formula.")
            break

        else:
            print("Invalid choice. Please try again.")

polygonareausingshoelace()