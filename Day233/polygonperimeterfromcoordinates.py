import math

def polygonperimeterfromcoordinates():

    while True:
        print("\nPolygon Perimeter from Coordinates:")
        print("1. Calculate Perimeter of a Polygon")
        print("2. Calculate Distance Between Two Vertices")
        print("3. Display All Side Lengths")
        print("4. Calculate Average Side Length")
        print("5. Check Whether Polygon is Regular")
        print("6. Exit")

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

            perimeter = 0

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]
                perimeter += math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

            print("Polygon Perimeter:", round(perimeter, 4))

        elif choice == "2":
            x1 = float(input("Enter first vertex x coordinate: "))
            y1 = float(input("Enter first vertex y coordinate: "))
            x2 = float(input("Enter second vertex x coordinate: "))
            y2 = float(input("Enter second vertex y coordinate: "))

            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            print("Distance Between Vertices:", round(distance, 4))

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

            print("Side Lengths:")

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]
                distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
                print("Side", i + 1, ":", round(distance, 4))

        elif choice == "4":
            n = int(input("Enter number of vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            points = []
            for i in range(n):
                x = float(input("Enter x coordinate of vertex " + str(i + 1) + ": "))
                y = float(input("Enter y coordinate of vertex " + str(i + 1) + ": "))
                points.append((x, y))

            perimeter = 0

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]
                perimeter += math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

            average = perimeter / n
            print("Average Side Length:", round(average, 4))

        elif choice == "5":
            n = int(input("Enter number of vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            points = []
            for i in range(n):
                x = float(input("Enter x coordinate of vertex " + str(i + 1) + ": "))
                y = float(input("Enter y coordinate of vertex " + str(i + 1) + ": "))
                points.append((x, y))

            lengths = []

            for i in range(n):
                x1, y1 = points[i]
                x2, y2 = points[(i + 1) % n]
                distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
                lengths.append(distance)

            if all(math.isclose(length, lengths[0], rel_tol=1e-9, abs_tol=1e-9)
                   for length in lengths):
                print("All sides are equal. The polygon is equilateral.")
            else:
                print("The polygon is not equilateral.")

        elif choice == "6":
            print("Exiting Polygon Perimeter from Coordinates.")
            break

        else:
            print("Invalid choice. Please try again.")

polygonperimeterfromcoordinates()