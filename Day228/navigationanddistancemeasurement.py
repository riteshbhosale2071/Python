def navigationanddistancemeasurement():
    import math

    while True:
        print("\nNAVIGATION AND DISTANCE MEASUREMENT SYSTEM")
        print("1. Calculate distance between two coordinates")
        print("2. Calculate direction and bearing")
        print("3. Calculate displacement from movement")
        print("4. Calculate distance using speed and time")
        print("5. Calculate travel time")
        print("6. Calculate distance using Pythagorean theorem")
        print("7. Calculate destination coordinates")
        print("8. Calculate total navigation distance")
        print("9. Convert bearing to compass direction")
        print("10. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                x1, y1 = map(float, input("Enter starting coordinates (x y): ").split())
                x2, y2 = map(float, input("Enter ending coordinates (x y): ").split())
                distance = math.hypot(x2 - x1, y2 - y1)
                print("Distance =", distance)

            elif choice == "2":
                x1, y1 = map(float, input("Enter starting coordinates (x y): ").split())
                x2, y2 = map(float, input("Enter destination coordinates (x y): ").split())
                dx, dy = x2 - x1, y2 - y1
                if dx == 0 and dy == 0:
                    print("Direction is undefined for identical points.")
                else:
                    bearing = math.degrees(math.atan2(dx, dy)) % 360
                    print("Bearing =", bearing, "degrees")
                    print("Direction =", navigationanddistancemeasurement.compass(bearing))

            elif choice == "3":
                east = float(input("Enter eastward displacement: "))
                north = float(input("Enter northward displacement: "))
                displacement = math.hypot(east, north)
                direction = math.degrees(math.atan2(east, north)) % 360
                print("Displacement =", displacement)
                print("Bearing =", direction, "degrees")

            elif choice == "4":
                speed = float(input("Enter speed: "))
                time = float(input("Enter travel time: "))
                if speed < 0 or time < 0:
                    raise ValueError("Speed and time cannot be negative.")
                print("Distance =", speed * time)

            elif choice == "5":
                distance = float(input("Enter distance: "))
                speed = float(input("Enter speed: "))
                if distance < 0 or speed <= 0:
                    raise ValueError("Distance must be non-negative and speed positive.")
                print("Travel time =", distance / speed)

            elif choice == "6":
                a = float(input("Enter first perpendicular distance: "))
                b = float(input("Enter second perpendicular distance: "))
                if a < 0 or b < 0:
                    raise ValueError("Distances cannot be negative.")
                print("Direct distance =", math.hypot(a, b))

            elif choice == "7":
                x = float(input("Enter starting x-coordinate: "))
                y = float(input("Enter starting y-coordinate: "))
                distance = float(input("Enter travel distance: "))
                bearing = float(input("Enter bearing in degrees: "))
                if distance < 0:
                    raise ValueError("Distance cannot be negative.")
                angle = math.radians(bearing)
                new_x = x + distance * math.sin(angle)
                new_y = y + distance * math.cos(angle)
                print("Destination coordinates =", (new_x, new_y))

            elif choice == "8":
                n = int(input("Enter number of route segments: "))
                if n < 1:
                    raise ValueError("Enter at least one segment.")
                total = 0
                for i in range(n):
                    distance = float(input(f"Enter distance of segment {i + 1}: "))
                    if distance < 0:
                        raise ValueError("Distance cannot be negative.")
                    total += distance
                print("Total navigation distance =", total)

            elif choice == "9":
                bearing = float(input("Enter bearing (0 to 360 degrees): "))
                if not 0 <= bearing <= 360:
                    raise ValueError("Bearing must be between 0 and 360.")
                print("Compass direction =", navigationanddistancemeasurement.compass(bearing))

            elif choice == "10":
                print("Navigation system closed.")
                break

            else:
                print("Invalid choice.")

        except ValueError as error:
            print("Invalid input:", error)


def compass_direction(bearing):
    directions = [
        "North", "North-East", "East", "South-East",
        "South", "South-West", "West", "North-West"
    ]
    return directions[int((bearing % 360 + 22.5) // 45) % 8]

navigationanddistancemeasurement.compass = compass_direction

navigationanddistancemeasurement()