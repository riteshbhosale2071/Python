import math

def nearestvertexfinder():

    while True:
        print("\nNearest Vertex Finder")
        print("1. Find Nearest Vertex of Triangle")
        print("2. Find Nearest Vertex of Quadrilateral")
        print("3. Find Nearest Vertex of Polygon")
        print("4. Find Farthest Vertex of Polygon")
        print("5. Display Distances from All Vertices")
        print("6. Rank Vertices by Distance")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Exiting Nearest Vertex Finder.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6"]:

            if choice == "1":
                n = 3

            elif choice == "2":
                n = 4

            else:
                n = int(input("Enter number of polygon vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            vertices = []
            distances = []

            for i in range(n):
                x = float(input(f"Enter x-coordinate of vertex {i + 1}: "))
                y = float(input(f"Enter y-coordinate of vertex {i + 1}: "))
                vertices.append((x, y))

            if len(set(vertices)) != n:
                print("Vertices must have distinct coordinates.")
                continue

            px = float(input("Enter reference point x-coordinate: "))
            py = float(input("Enter reference point y-coordinate: "))

            for i in range(n):
                x, y = vertices[i]

                distance = math.sqrt((x - px) ** 2 + (y - py) ** 2)
                distances.append(distance)

            if choice in ["1", "2", "3"]:
                minimum = min(distances)

                print("\nReference Point:", (px, py))
                print("Minimum Distance:", round(minimum, 4))

                for i in range(n):
                    if math.isclose(distances[i], minimum, abs_tol=1e-9):
                        print("Nearest Vertex:", i + 1)
                        print("Vertex Coordinates:", vertices[i])

            elif choice == "4":
                maximum = max(distances)

                print("\nReference Point:", (px, py))
                print("Maximum Distance:", round(maximum, 4))

                for i in range(n):
                    if math.isclose(distances[i], maximum, abs_tol=1e-9):
                        print("Farthest Vertex:", i + 1)
                        print("Vertex Coordinates:", vertices[i])

            elif choice == "5":
                print("\nDistances from All Vertices")

                for i in range(n):
                    print("Vertex:", i + 1)
                    print("Coordinates:", vertices[i])
                    print("Distance:", round(distances[i], 4))

                average = sum(distances) / n

                print("\nMinimum Distance:", round(min(distances), 4))
                print("Maximum Distance:", round(max(distances), 4))
                print("Average Distance:", round(average, 4))

            elif choice == "6":
                ranked_vertices = []

                for i in range(n):
                    ranked_vertices.append(
                        (distances[i], i + 1, vertices[i])
                    )

                ranked_vertices.sort()

                print("\nVertices Ranked from Nearest to Farthest")

                for rank, details in enumerate(ranked_vertices, start=1):
                    distance, vertex_number, coordinates = details

                    print("\nPosition:", rank)
                    print("Vertex Number:", vertex_number)
                    print("Coordinates:", coordinates)
                    print("Distance:", round(distance, 4))

        else:
            print("Invalid choice. Please try again.")

nearestvertexfinder()