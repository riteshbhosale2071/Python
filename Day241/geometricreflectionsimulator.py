def geometricreflectionsimulator():
    while True:
        print("\nGeometric Reflection Simulator")
        print("1. Reflect a point about the X-axis")
        print("2. Reflect a point about the Y-axis")
        print("3. Reflect a point about the origin")
        print("4. Reflect a point about y = x")
        print("5. Reflect a point about y = -x")
        print("6. Reflect a triangle about an axis")
        print("7. Reflect a point about x = a")
        print("8. Reflect a point about y = b")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "7", "8"]:
            x = float(input("Enter x-coordinate: "))
            y = float(input("Enter y-coordinate: "))

            if choice == "1":
                rx, ry = x, -y

            elif choice == "2":
                rx, ry = -x, y

            elif choice == "3":
                rx, ry = -x, -y

            elif choice == "4":
                rx, ry = y, x

            elif choice == "5":
                rx, ry = -y, -x

            elif choice == "7":
                a = float(input("Enter value of a: "))
                rx, ry = 2 * a - x, y

            elif choice == "8":
                b = float(input("Enter value of b: "))
                rx, ry = x, 2 * b - y

            print("Original point:", (x, y))
            print("Reflected point:", (rx, ry))

        elif choice == "6":
            points = []

            for name in ["A", "B", "C"]:
                x = float(input(f"Enter {name} x-coordinate: "))
                y = float(input(f"Enter {name} y-coordinate: "))
                points.append((x, y))

            (x1, y1), (x2, y2), (x3, y3) = points

            area = abs(x1 * (y2 - y3) +
                       x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            if area == 0:
                print("Invalid triangle.")
                continue

            print("1. X-axis")
            print("2. Y-axis")
            axis = input("Select reflection axis: ")

            if axis not in ["1", "2"]:
                print("Invalid axis.")
                continue

            for name, (x, y) in zip(["A", "B", "C"], points):
                if axis == "1":
                    rx, ry = x, -y
                else:
                    rx, ry = -x, y

                print(f"{name}: ({x}, {y}) -> ({rx}, {ry})")

            print("Original area:", round(area, 2))
            print("Reflected area:", round(area, 2))

        elif choice == "9":
            print("Program exited.")
            break

        else:
            print("Invalid choice. Try again.")

geometricreflectionsimulator()