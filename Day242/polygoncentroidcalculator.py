def polygoncentroidcalculator():
    while True:
        print("\nPolygon Centroid Calculator")
        print("1. Calculate Triangle Centroid")
        print("2. Calculate Rectangle Centroid")
        print("3. Calculate Polygon Centroid")
        print("4. Calculate Polygon Area and Centroid")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            area = abs(
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            ) / 2

            if area > 0:
                cx = (x1 + x2 + x3) / 3
                cy = (y1 + y2 + y3) / 3

                print("Triangle Centroid:", (round(cx, 2), round(cy, 2)))
            else:
                print("Invalid triangle. Points are collinear or repeated.")

        elif choice == "2":
            x1 = float(input("Enter x-coordinate of first corner: "))
            y1 = float(input("Enter y-coordinate of first corner: "))
            x2 = float(input("Enter x-coordinate of opposite corner: "))
            y2 = float(input("Enter y-coordinate of opposite corner: "))

            # Rectangle sides are assumed to be parallel to the coordinate axes.
            if x1 != x2 and y1 != y2:
                cx = (x1 + x2) / 2
                cy = (y1 + y2) / 2

                print("Rectangle Centroid:", (round(cx, 2), round(cy, 2)))
            else:
                print("Invalid rectangle coordinates.")

        elif choice == "3" or choice == "4":
            n = int(input("Enter number of polygon vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            vertices = []

            # Assumes a simple, non-self-intersecting polygon.
            print("Enter vertices in clockwise or anticlockwise order.")

            for i in range(n):
                x = float(input(f"Enter x-coordinate of vertex {i + 1}: "))
                y = float(input(f"Enter y-coordinate of vertex {i + 1}: "))
                vertices.append((x, y))

            area_sum = 0
            cx_sum = 0
            cy_sum = 0

            for i in range(n):
                j = (i + 1) % n

                x1, y1 = vertices[i]
                x2, y2 = vertices[j]

                cross = x1 * y2 - x2 * y1

                area_sum += cross
                cx_sum += (x1 + x2) * cross
                cy_sum += (y1 + y2) * cross

            signed_area = area_sum / 2

            if signed_area == 0:
                print("Invalid polygon. Area cannot be zero.")
            else:
                cx = cx_sum / (6 * signed_area)
                cy = cy_sum / (6 * signed_area)

                if choice == "4":
                    print("Polygon Area:", round(abs(signed_area), 2))

                print("Centroid X-coordinate:", round(cx, 2))
                print("Centroid Y-coordinate:", round(cy, 2))
                print("Polygon Centroid:", (round(cx, 2), round(cy, 2)))

        elif choice == "5":
            print("Exiting Polygon Centroid Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

polygoncentroidcalculator()