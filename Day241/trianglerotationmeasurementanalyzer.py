import math

def trianglerotationmeasurementanalyzer():
    while True:
        print("\nTriangle Rotation Measurement Analyzer")
        print("1. Rotate triangle about origin")
        print("2. Rotate triangle about a given point")
        print("3. Rotate triangle clockwise")
        print("4. Rotate triangle by 90, 180 or 270 degrees")
        print("5. Compare side lengths before and after rotation")
        print("6. Compare areas before and after rotation")
        print("7. Calculate displacement of vertices")
        print("8. Calculate angle of rotation between two points")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "6", "7"]:
            points = []

            for name in ["A", "B", "C"]:
                x = float(input(f"Enter {name} x-coordinate: "))
                y = float(input(f"Enter {name} y-coordinate: "))
                points.append((x, y))

            (x1, y1), (x2, y2), (x3, y3) = points

            area = abs(x1 * (y2 - y3) +
                       x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            if math.isclose(area, 0, abs_tol=1e-9):
                print("Invalid triangle. Points must not be collinear.")
                continue

            h, k = 0, 0

            if choice == "2":
                h = float(input("Enter centre x-coordinate: "))
                k = float(input("Enter centre y-coordinate: "))

            if choice == "4":
                print("1. Rotate by 90 degrees")
                print("2. Rotate by 180 degrees")
                print("3. Rotate by 270 degrees")

                rotation = input("Select rotation: ")

                if rotation == "1":
                    angle = 90
                elif rotation == "2":
                    angle = 180
                elif rotation == "3":
                    angle = 270
                else:
                    print("Invalid rotation.")
                    continue
            else:
                angle = float(input("Enter rotation angle in degrees: "))

            if choice == "3":
                angle = -abs(angle)

            theta = math.radians(angle)
            rotated = []

            for x, y in points:
                rx = h + (x - h) * math.cos(theta) - (y - k) * math.sin(theta)
                ry = k + (x - h) * math.sin(theta) + (y - k) * math.cos(theta)
                rotated.append((rx, ry))

            print("\nOriginal and rotated coordinates:")

            for name, original, new in zip(["A", "B", "C"], points, rotated):
                print(f"{name}: {original} -> ({new[0]:.2f}, {new[1]:.2f})")

            if choice == "5":
                print("\nSide Length Comparison:")

                for i, j, name in [(0, 1, "AB"), (1, 2, "BC"), (2, 0, "CA")]:
                    original = math.dist(points[i], points[j])
                    new = math.dist(rotated[i], rotated[j])

                    print(f"Original {name}: {original:.2f}")
                    print(f"Rotated {name}: {new:.2f}")

            elif choice == "6":
                (a, b), (c, d), (e, f) = rotated

                new_area = abs(a * (d - f) +
                               c * (f - b) +
                               e * (b - d)) / 2

                print("Original area:", round(area, 2))
                print("Rotated area:", round(new_area, 2))

            elif choice == "7":
                print("\nVertex Displacement:")

                for name, original, new in zip(["A", "B", "C"], points, rotated):
                    distance = math.dist(original, new)
                    print(f"Displacement of {name}: {distance:.2f} units")

        elif choice == "8":
            h = float(input("Enter centre x-coordinate: "))
            k = float(input("Enter centre y-coordinate: "))

            x1 = float(input("Enter original x-coordinate: "))
            y1 = float(input("Enter original y-coordinate: "))
            x2 = float(input("Enter rotated x-coordinate: "))
            y2 = float(input("Enter rotated y-coordinate: "))

            if (x1 == h and y1 == k) or (x2 == h and y2 == k):
                print("Rotation angle is undefined at the centre.")
                continue

            if not math.isclose(math.hypot(x1 - h, y1 - k),
                                math.hypot(x2 - h, y2 - k)):
                print("Points cannot be related by rotation about this centre.")
                continue

            angle1 = math.atan2(y1 - k, x1 - h)
            angle2 = math.atan2(y2 - k, x2 - h)

            angle = math.degrees(angle2 - angle1) % 360

            print("Counterclockwise rotation:", round(angle, 2), "degrees")
            print("Clockwise rotation:", round((360 - angle) % 360, 2), "degrees")

        elif choice == "9":
            print("Program exited.")
            break

        else:
            print("Invalid choice. Try again.")

trianglerotationmeasurementanalyzer()