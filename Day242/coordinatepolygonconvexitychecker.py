import math

def coordinatepolygonconvexitychecker():

    while True:
        print("\nCoordinate Polygon Convexity Checker")
        print("1. Check Quadrilateral Convexity")
        print("2. Check Polygon Convexity")
        print("3. Display Cross Products of Vertices")
        print("4. Determine Polygon Orientation")
        print("5. Identify Reflex Vertices")
        print("6. Display Complete Polygon Analysis")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Exiting Coordinate Polygon Convexity Checker.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6"]:

            if choice == "1":
                n = 4
            else:
                n = int(input("Enter number of polygon vertices: "))

            if n < 3:
                print("A polygon must have at least 3 vertices.")
                continue

            vertices = []
            cross_products = []

            # Assumes a simple, non-self-intersecting polygon.
            print("Enter vertices in clockwise or anticlockwise order.")

            for i in range(n):
                x = float(input(f"Enter x-coordinate of vertex {i + 1}: "))
                y = float(input(f"Enter y-coordinate of vertex {i + 1}: "))
                vertices.append((x, y))

            if len(set(vertices)) != n:
                print("Polygon vertices must be distinct.")
                continue

            area_sum = 0
            perimeter = 0

            for i in range(n):
                x1, y1 = vertices[i]
                x2, y2 = vertices[(i + 1) % n]

                area_sum += x1 * y2 - x2 * y1
                perimeter += math.hypot(x2 - x1, y2 - y1)

            signed_area = area_sum / 2

            if math.isclose(signed_area, 0, abs_tol=1e-9):
                print("Invalid polygon. Area cannot be zero.")
                continue

            positive = 0
            negative = 0
            zero = 0

            for i in range(n):
                x1, y1 = vertices[(i - 1) % n]
                x2, y2 = vertices[i]
                x3, y3 = vertices[(i + 1) % n]

                cross = (
                    (x2 - x1) * (y3 - y2) -
                    (y2 - y1) * (x3 - x2)
                )

                cross_products.append(cross)

                if math.isclose(cross, 0, abs_tol=1e-9):
                    zero += 1

                elif cross > 0:
                    positive += 1

                else:
                    negative += 1

            if positive > 0 and negative > 0:
                polygon_type = "Concave Polygon"

            elif zero > 0:
                polygon_type = "Convex Polygon with Collinear Vertices"

            else:
                polygon_type = "Strictly Convex Polygon"

            if signed_area > 0:
                orientation = "Anticlockwise"
            else:
                orientation = "Clockwise"

            reflex_vertices = []

            for i in range(n):
                cross = cross_products[i]

                if not math.isclose(cross, 0, abs_tol=1e-9):
                    if cross * signed_area < 0:
                        reflex_vertices.append(i)

            if choice == "1" or choice == "2":
                print("Polygon Type:", polygon_type)

            elif choice == "3":
                print("\nCross Products of Vertices")

                for i in range(n):
                    print("Vertex:", i + 1)
                    print("Coordinates:", vertices[i])
                    print("Cross Product:", round(cross_products[i], 4))

                print("\nPositive Cross Products:", positive)
                print("Negative Cross Products:", negative)
                print("Zero Cross Products:", zero)

            elif choice == "4":
                print("Signed Area:", round(signed_area, 4))
                print("Polygon Orientation:", orientation)

            elif choice == "5":
                if not reflex_vertices:
                    print("No reflex vertices found.")
                else:
                    print("\nReflex Vertices")

                    for i in reflex_vertices:
                        print("Vertex Number:", i + 1)
                        print("Coordinates:", vertices[i])

                print("Total Reflex Vertices:", len(reflex_vertices))

            elif choice == "6":
                print("\nComplete Polygon Analysis")
                print("Number of Vertices:", n)
                print("Number of Sides:", n)
                print("Polygon Type:", polygon_type)
                print("Polygon Orientation:", orientation)
                print("Polygon Area:", round(abs(signed_area), 4))
                print("Polygon Perimeter:", round(perimeter, 4))
                print("Interior Angle Sum:", (n - 2) * 180, "degrees")
                print("Positive Cross Products:", positive)
                print("Negative Cross Products:", negative)
                print("Zero Cross Products:", zero)
                print("Total Reflex Vertices:", len(reflex_vertices))

                if reflex_vertices:
                    print("\nReflex Vertex Coordinates:")

                    for i in reflex_vertices:
                        print("Vertex", i + 1, ":", vertices[i])

        else:
            print("Invalid choice. Please try again.")

coordinatepolygonconvexitychecker()