def circlegeometryrelationshipdatabase():
    import math

    circles = []

    while True:
        print("Circle Geometry Relationship Database:")
        print("1. Add Circle")
        print("2. Display All Circles")
        print("3. Calculate Circle Properties")
        print("4. Compare Two Circles")
        print("5. Check Circle Relationship")
        print("6. Search Circle by ID")
        print("7. Delete Circle")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            circle_id = input("Enter circle ID: ")
            x = float(input("Enter center X-coordinate: "))
            y = float(input("Enter center Y-coordinate: "))
            r = float(input("Enter radius: "))

            if r <= 0:
                print("Radius must be positive.")
            elif any(circle["id"] == circle_id for circle in circles):
                print("Circle ID already exists.")
            else:
                circles.append({
                    "id": circle_id,
                    "x": x,
                    "y": y,
                    "radius": r
                })
                print("Circle added successfully.")

        elif choice == "2":
            if not circles:
                print("No circles available in database.")
            else:
                print("\nCircle Records:")
                for circle in circles:
                    print("ID:", circle["id"])
                    print("Center:", (circle["x"], circle["y"]))
                    print("Radius:", circle["radius"])

        elif choice == "3":
            circle_id = input("Enter circle ID: ")
            found = False

            for circle in circles:
                if circle["id"] == circle_id:
                    r = circle["radius"]
                    area = math.pi * r ** 2
                    circumference = 2 * math.pi * r

                    print("Circle ID:", circle["id"])
                    print("Area:", round(area, 2))
                    print("Circumference:", round(circumference, 2))
                    print("Diameter:", round(2 * r, 2))
                    found = True
                    break

            if not found:
                print("Circle not found.")

        elif choice == "4":
            id1 = input("Enter first circle ID: ")
            id2 = input("Enter second circle ID: ")

            c1 = None
            c2 = None

            for circle in circles:
                if circle["id"] == id1:
                    c1 = circle
                if circle["id"] == id2:
                    c2 = circle

            if c1 is None or c2 is None:
                print("One or both circles were not found.")
            else:
                d = math.sqrt((c2["x"] - c1["x"])**2 +
                              (c2["y"] - c1["y"])**2)

                print("Center distance:", round(d, 2))
                print("Radius difference:",
                      round(abs(c1["radius"] - c2["radius"]), 2))
                print("Radius sum:",
                      round(c1["radius"] + c2["radius"], 2))

        elif choice == "5":
            id1 = input("Enter first circle ID: ")
            id2 = input("Enter second circle ID: ")

            c1 = None
            c2 = None

            for circle in circles:
                if circle["id"] == id1:
                    c1 = circle
                if circle["id"] == id2:
                    c2 = circle

            if c1 is None or c2 is None:
                print("One or both circles were not found.")
            else:
                d = math.sqrt((c2["x"] - c1["x"])**2 +
                              (c2["y"] - c1["y"])**2)
                r1 = c1["radius"]
                r2 = c2["radius"]

                if d == 0 and r1 == r2:
                    print("The circles are coincident.")
                elif d == r1 + r2:
                    print("The circles touch externally.")
                elif d == abs(r1 - r2):
                    print("The circles touch internally.")
                elif d > r1 + r2:
                    print("The circles are separate.")
                elif d < abs(r1 - r2):
                    print("One circle lies inside the other without touching.")
                else:
                    print("The circles intersect at two points.")

        elif choice == "6":
            circle_id = input("Enter circle ID to search: ")
            found = False

            for circle in circles:
                if circle["id"] == circle_id:
                    print("Circle found.")
                    print("ID:", circle["id"])
                    print("Center:", (circle["x"], circle["y"]))
                    print("Radius:", circle["radius"])
                    found = True
                    break

            if not found:
                print("Circle not found.")

        elif choice == "7":
            circle_id = input("Enter circle ID to delete: ")
            found = False

            for circle in circles:
                if circle["id"] == circle_id:
                    circles.remove(circle)
                    print("Circle deleted successfully.")
                    found = True
                    break

            if not found:
                print("Circle not found.")

        elif choice == "8":
            print("Exiting Circle Geometry Relationship Database.")
            break

        else:
            print("Invalid choice. Please try again.")

circlegeometryrelationshipdatabase()