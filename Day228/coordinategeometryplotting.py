def coordinategeometryplotting():
    import matplotlib.pyplot as plt

    while True:
        print("\nCOORDINATE GEOMETRY PLOTTING APPLICATION")
        print("1. Plot a single point")
        print("2. Plot multiple points")
        print("3. Plot a line between two points")
        print("4. Plot a triangle")
        print("5. Plot a quadrilateral")
        print("6. Plot a circle")
        print("7. Plot a polygon")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "8":
            print("Application closed.")
            break

        plt.figure()
        plt.axhline(0, color="black", linewidth=0.8)
        plt.axvline(0, color="black", linewidth=0.8)
        plt.grid(True)
        plt.xlabel("X-axis")
        plt.ylabel("Y-axis")
        plt.title("Coordinate Geometry Plot")

        try:
            if choice == "1":
                x = float(input("Enter x-coordinate: "))
                y = float(input("Enter y-coordinate: "))
                plt.scatter(x, y, color="red")
                plt.text(x, y, f" ({x}, {y})")

            elif choice == "2":
                n = int(input("Enter number of points: "))
                if n < 1:
                    raise ValueError("Enter at least one point.")
                points = []
                for i in range(n):
                    x = float(input(f"Enter x-coordinate of point {i + 1}: "))
                    y = float(input(f"Enter y-coordinate of point {i + 1}: "))
                    points.append((x, y))
                xs, ys = zip(*points)
                plt.scatter(xs, ys, color="red")
                for x, y in points:
                    plt.text(x, y, f" ({x}, {y})")

            elif choice == "3":
                x1, y1 = map(float, input("Enter first point (x1 y1): ").split())
                x2, y2 = map(float, input("Enter second point (x2 y2): ").split())
                plt.plot([x1, x2], [y1, y2], marker="o")
                plt.text(x1, y1, f" ({x1}, {y1})")
                plt.text(x2, y2, f" ({x2}, {y2})")

            elif choice in ("4", "5", "7"):
                n = {"4": 3, "5": 4}.get(choice)
                if n is None:
                    n = int(input("Enter number of polygon vertices: "))
                if n < 3:
                    raise ValueError("A polygon needs at least three vertices.")

                points = []
                for i in range(n):
                    x, y = map(float, input(f"Enter vertex {i + 1} (x y): ").split())
                    points.append((x, y))

                points.append(points[0])
                xs, ys = zip(*points)
                plt.plot(xs, ys, marker="o")
                for x, y in points[:-1]:
                    plt.text(x, y, f" ({x}, {y})")

            elif choice == "6":
                x = float(input("Enter circle center x-coordinate: "))
                y = float(input("Enter circle center y-coordinate: "))
                radius = float(input("Enter circle radius: "))
                if radius <= 0:
                    raise ValueError("Radius must be positive.")
                circle = plt.Circle((x, y), radius, fill=False, color="blue")
                plt.gca().add_patch(circle)
                plt.scatter(x, y, color="red")
                plt.text(x, y, f" Center ({x}, {y})")

            else:
                print("Invalid choice.")
                plt.close()
                continue

            plt.axis("equal")
            plt.legend(["Shape or line"] if choice not in ("1", "2", "6") else ["Points"])
            plt.show()

        except ValueError as error:
            plt.close()
            print("Invalid input:", error)

coordinategeometryplotting()