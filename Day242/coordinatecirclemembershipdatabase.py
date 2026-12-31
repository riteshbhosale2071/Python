import math

def coordinatecirclemembershipdatabase():

    circles = {}
    records = []

    while True:
        print("\nCoordinate Circle Membership Database")
        print("1. Add Circle")
        print("2. Display All Circles")
        print("3. Check Point Membership")
        print("4. Check Point Membership in All Circles")
        print("5. Display Circle Equation")
        print("6. Display Membership Records")
        print("7. Delete Circle")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter circle name: ").strip()

            if not name or name in circles:
                print("Enter a unique circle name.")
                continue

            x = float(input("Enter centre x-coordinate: "))
            y = float(input("Enter centre y-coordinate: "))
            radius = float(input("Enter circle radius: "))

            if radius > 0:
                circles[name] = (x, y, radius)
                print("Circle added successfully.")
            else:
                print("Radius must be positive.")

        elif choice == "2":
            if not circles:
                print("No circles available.")
            else:
                for name, details in circles.items():
                    x, y, radius = details

                    print("\nCircle Name:", name)
                    print("Centre:", (x, y))
                    print("Radius:", radius)
                    print("Area:", round(math.pi * radius ** 2, 2))
                    print("Circumference:", round(2 * math.pi * radius, 2))

        elif choice == "3":
            name = input("Enter circle name: ")

            if name not in circles:
                print("Circle not found.")
                continue

            x, y, radius = circles[name]

            px = float(input("Enter point x-coordinate: "))
            py = float(input("Enter point y-coordinate: "))

            distance = math.hypot(px - x, py - y)

            if math.isclose(distance, radius, rel_tol=1e-9, abs_tol=1e-9):
                result = "On the Circle"

            elif distance < radius:
                result = "Inside the Circle"

            else:
                result = "Outside the Circle"

            print("Point:", (px, py))
            print("Distance from Centre:", round(distance, 4))
            print("Circle Radius:", radius)
            print("Membership Result:", result)

            records.append((name, px, py, result))

        elif choice == "4":
            if not circles:
                print("No circles available.")
                continue

            px = float(input("Enter point x-coordinate: "))
            py = float(input("Enter point y-coordinate: "))

            inside = 0
            outside = 0
            boundary = 0

            for name, details in circles.items():
                x, y, radius = details
                distance = math.hypot(px - x, py - y)

                if math.isclose(distance, radius, rel_tol=1e-9, abs_tol=1e-9):
                    result = "On the Circle"
                    boundary += 1

                elif distance < radius:
                    result = "Inside the Circle"
                    inside += 1

                else:
                    result = "Outside the Circle"
                    outside += 1

                print(name, ":", result)
                records.append((name, px, py, result))

            print("\nMembership Summary")
            print("Total Circles:", len(circles))
            print("Inside Circles:", inside)
            print("On Circle Boundaries:", boundary)
            print("Outside Circles:", outside)

        elif choice == "5":
            name = input("Enter circle name: ")

            if name in circles:
                x, y, radius = circles[name]

                print("Standard Circle Equation:")
                print(f"(x - ({x}))^2 + (y - ({y}))^2 = {radius ** 2}")

                d = -2 * x
                e = -2 * y
                f = x ** 2 + y ** 2 - radius ** 2

                print("General Circle Equation:")
                print(f"x^2 + y^2 + ({d})x + ({e})y + ({f}) = 0")
            else:
                print("Circle not found.")

        elif choice == "6":
            if not records:
                print("No membership records available.")
            else:
                print("\nMembership Records")

                for i, record in enumerate(records, start=1):
                    name, px, py, result = record

                    print("\nRecord Number:", i)
                    print("Circle Name:", name)
                    print("Point:", (px, py))
                    print("Membership:", result)

                print("\nTotal Records:", len(records))

        elif choice == "7":
            name = input("Enter circle name to delete: ")

            if name in circles:
                del circles[name]

                records = [
                    record for record in records
                    if record[0] != name
                ]

                print("Circle and associated records deleted successfully.")
            else:
                print("Circle not found.")

        elif choice == "8":
            print("Exiting Coordinate Circle Membership Database.")
            break

        else:
            print("Invalid choice. Please try again.")

coordinatecirclemembershipdatabase()