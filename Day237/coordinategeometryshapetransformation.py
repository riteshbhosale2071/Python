import math

def coordinategeometryshapetransformation():

    while True:
        print("\nCoordinate Geometry Shape Transformation Game")
        print("1. Translate a Shape")
        print("2. Reflect a Shape Across X-Axis")
        print("3. Reflect a Shape Across Y-Axis")
        print("4. Rotate a Shape Around Origin")
        print("5. Enlarge or Reduce a Shape")
        print("6. Calculate Shape Coordinates After Transformation")
        print("7. Calculate Distance Between Original and New Point")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "6"]:
            n = int(input("Enter number of vertices: "))

            if n < 3:
                print("A shape must have at least 3 vertices.")
                continue

            points = []

            for i in range(n):
                x = float(input("Enter x-coordinate of vertex " + str(i + 1) + ": "))
                y = float(input("Enter y-coordinate of vertex " + str(i + 1) + ": "))
                points.append((x, y))

            new_points = []

            if choice == "1":
                tx = float(input("Enter horizontal translation: "))
                ty = float(input("Enter vertical translation: "))

                for x, y in points:
                    new_points.append((x + tx, y + ty))

            elif choice == "2":
                for x, y in points:
                    new_points.append((x, -y))

            elif choice == "3":
                for x, y in points:
                    new_points.append((-x, y))

            elif choice == "4":
                angle = float(input("Enter rotation angle in degrees: "))
                radians = math.radians(angle)

                for x, y in points:
                    new_x = x * math.cos(radians) - y * math.sin(radians)
                    new_y = x * math.sin(radians) + y * math.cos(radians)
                    new_points.append((new_x, new_y))

            elif choice == "5":
                scale = float(input("Enter enlargement or reduction scale factor: "))

                if scale <= 0:
                    print("Scale factor must be positive.")
                    continue

                for x, y in points:
                    new_points.append((x * scale, y * scale))

            elif choice == "6":
                tx = float(input("Enter horizontal translation: "))
                ty = float(input("Enter vertical translation: "))
                angle = float(input("Enter rotation angle in degrees: "))
                scale = float(input("Enter scale factor: "))

                if scale <= 0:
                    print("Scale factor must be positive.")
                    continue

                radians = math.radians(angle)

                for x, y in points:
                    x = x * scale
                    y = y * scale

                    new_x = x * math.cos(radians) - y * math.sin(radians)
                    new_y = x * math.sin(radians) + y * math.cos(radians)

                    new_points.append((new_x + tx, new_y + ty))

            print("\nOriginal Coordinates:")
            for i, point in enumerate(points):
                print("Vertex", i + 1, "=", point)

            print("\nTransformed Coordinates:")
            for i, point in enumerate(new_points):
                print("Vertex", i + 1, "=", point)

        elif choice == "7":
            x1 = float(input("Enter original x-coordinate: "))
            y1 = float(input("Enter original y-coordinate: "))
            x2 = float(input("Enter new x-coordinate: "))
            y2 = float(input("Enter new y-coordinate: "))

            distance = math.hypot(x2 - x1, y2 - y1)
            print("Distance Between Points =", distance)

        elif choice == "8":
            print("Exiting Coordinate Geometry Shape Transformation Game.")
            break

        else:
            print("Invalid choice. Please try again.")

coordinategeometryshapetransformation()