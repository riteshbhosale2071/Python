import math

def triangleorientationdetector():

    while True:
        print("\nTriangle Orientation Detector")
        print("1. Determine Triangle Orientation")
        print("2. Calculate Signed Area")
        print("3. Check Collinearity of Vertices")
        print("4. Reverse Triangle Orientation")
        print("5. Arrange Vertices in Anticlockwise Order")
        print("6. Arrange Vertices in Clockwise Order")
        print("7. Display Complete Triangle Orientation Details")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "8":
            print("Exiting Triangle Orientation Detector.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6", "7"]:
            try:
                x1 = float(input("Enter x-coordinate of A: "))
                y1 = float(input("Enter y-coordinate of A: "))
                x2 = float(input("Enter x-coordinate of B: "))
                y2 = float(input("Enter y-coordinate of B: "))
                x3 = float(input("Enter x-coordinate of C: "))
                y3 = float(input("Enter y-coordinate of C: "))
            except ValueError:
                print("Please enter valid numerical coordinates.")
                continue

            A = (x1, y1)
            B = (x2, y2)
            C = (x3, y3)

            if len(set([A, B, C])) != 3:
                print("Triangle vertices must be distinct.")
                continue

            cross_product = (
                (x2 - x1) * (y3 - y1) -
                (y2 - y1) * (x3 - x1)
            )

            signed_area = cross_product / 2
            area = abs(signed_area)

            if math.isclose(cross_product, 0, abs_tol=1e-9):
                orientation = "Collinear"

            elif cross_product > 0:
                orientation = "Anticlockwise"

            else:
                orientation = "Clockwise"

            if choice == "1":
                print("Triangle Orientation:", orientation)

                if orientation == "Collinear":
                    print("The points do not form a valid triangle.")

            elif choice == "2":
                print("Cross Product:", round(cross_product, 4))
                print("Signed Area:", round(signed_area, 4))
                print("Actual Area:", round(area, 4))

            elif choice == "3":
                if orientation == "Collinear":
                    print("The three vertices are collinear.")
                    print("Triangle cannot be formed.")
                else:
                    print("The three vertices are non-collinear.")
                    print("A valid triangle can be formed.")

            elif choice == "4":
                if orientation == "Collinear":
                    print("Cannot reverse orientation of collinear points.")
                    continue

                print("Original Vertex Order:", [A, B, C])
                print("Original Orientation:", orientation)

                reversed_vertices = [A, C, B]

                if orientation == "Clockwise":
                    new_orientation = "Anticlockwise"
                else:
                    new_orientation = "Clockwise"

                print("Reversed Vertex Order:", reversed_vertices)
                print("New Orientation:", new_orientation)
                print("New Signed Area:", round(-signed_area, 4))

            elif choice == "5":
                if orientation == "Collinear":
                    print("Cannot arrange collinear points.")
                    continue

                if orientation == "Clockwise":
                    vertices = [A, C, B]
                else:
                    vertices = [A, B, C]

                print("Anticlockwise Vertex Order:")

                for i in range(3):
                    print("Vertex", i + 1, ":", vertices[i])

            elif choice == "6":
                if orientation == "Collinear":
                    print("Cannot arrange collinear points.")
                    continue

                if orientation == "Anticlockwise":
                    vertices = [A, C, B]
                else:
                    vertices = [A, B, C]

                print("Clockwise Vertex Order:")

                for i in range(3):
                    print("Vertex", i + 1, ":", vertices[i])

            elif choice == "7":
                ab = math.hypot(x2 - x1, y2 - y1)
                bc = math.hypot(x3 - x2, y3 - y2)
                ca = math.hypot(x1 - x3, y1 - y3)

                perimeter = ab + bc + ca

                gx = (x1 + x2 + x3) / 3
                gy = (y1 + y2 + y3) / 3

                print("\nComplete Triangle Orientation Details")
                print("Vertex A:", A)
                print("Vertex B:", B)
                print("Vertex C:", C)
                print("Cross Product:", round(cross_product, 4))
                print("Signed Area:", round(signed_area, 4))
                print("Orientation:", orientation)

                if orientation == "Collinear":
                    print("Triangle Status: Invalid")
                    print("The vertices lie on the same straight line.")

                else:
                    print("Triangle Status: Valid")
                    print("Side AB:", round(ab, 4))
                    print("Side BC:", round(bc, 4))
                    print("Side CA:", round(ca, 4))
                    print("Triangle Area:", round(area, 4))
                    print("Triangle Perimeter:", round(perimeter, 4))
                    print("Centroid:", (round(gx, 4), round(gy, 4)))

                    if orientation == "Anticlockwise":
                        print("Anticlockwise Order:", [A, B, C])
                        print("Clockwise Order:", [A, C, B])
                    else:
                        print("Clockwise Order:", [A, B, C])
                        print("Anticlockwise Order:", [A, C, B])

        else:
            print("Invalid choice. Please try again.")

triangleorientationdetector()