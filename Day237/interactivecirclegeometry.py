import math

def interactivecirclegeometry():

    while True:
        print("\nInteractive Circle Geometry Simulator")
        print("1. Calculate Circle Area")
        print("2. Calculate Circle Circumference")
        print("3. Calculate Chord Length")
        print("4. Calculate Arc Length")
        print("5. Calculate Sector Area")
        print("6. Calculate Tangent Length")
        print("7. Calculate Distance Between Two Points")
        print("8. Calculate Circle Equation")
        print("9. Check Point Inside, Outside or On Circle")
        print("10. Calculate Angle at Centre")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter radius: "))

            if radius > 0:
                area = math.pi * radius ** 2
                print("Circle Area =", area)
            else:
                print("Radius must be positive.")

        elif choice == "2":
            radius = float(input("Enter radius: "))

            if radius > 0:
                circumference = 2 * math.pi * radius
                print("Circumference =", circumference)
            else:
                print("Radius must be positive.")

        elif choice == "3":
            radius = float(input("Enter radius: "))
            angle = float(input("Enter central angle in degrees: "))

            if radius > 0 and 0 <= angle <= 180:
                chord = 2 * radius * math.sin(math.radians(angle / 2))
                print("Chord Length =", chord)
            else:
                print("Enter valid radius and angle.")

        elif choice == "4":
            radius = float(input("Enter radius: "))
            angle = float(input("Enter central angle in degrees: "))

            if radius > 0 and 0 <= angle <= 360:
                arc = (angle / 360) * 2 * math.pi * radius
                print("Arc Length =", arc)
            else:
                print("Enter valid radius and angle.")

        elif choice == "5":
            radius = float(input("Enter radius: "))
            angle = float(input("Enter central angle in degrees: "))

            if radius > 0 and 0 <= angle <= 360:
                area = (angle / 360) * math.pi * radius ** 2
                print("Sector Area =", area)
            else:
                print("Enter valid radius and angle.")

        elif choice == "6":
            radius = float(input("Enter radius: "))
            distance = float(input("Enter distance from centre to external point: "))

            if radius > 0 and distance > radius:
                tangent = math.sqrt(distance ** 2 - radius ** 2)
                print("Tangent Length =", tangent)
            else:
                print("External point distance must be greater than radius.")

        elif choice == "7":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))

            distance = math.hypot(x2 - x1, y2 - y1)
            print("Distance Between Points =", distance)

        elif choice == "8":
            x = float(input("Enter circle centre x-coordinate: "))
            y = float(input("Enter circle centre y-coordinate: "))
            radius = float(input("Enter radius: "))

            if radius > 0:
                print("(X -", x, ")^2 + (Y -", y, ")^2 =", radius ** 2)
            else:
                print("Radius must be positive.")

        elif choice == "9":
            x = float(input("Enter circle centre x-coordinate: "))
            y = float(input("Enter circle centre y-coordinate: "))
            radius = float(input("Enter radius: "))
            px = float(input("Enter point x-coordinate: "))
            py = float(input("Enter point y-coordinate: "))

            if radius > 0:
                distance = math.hypot(px - x, py - y)
                print("Distance from Centre =", distance)

                if math.isclose(distance, radius, rel_tol=1e-6):
                    print("Point lies on the circle.")
                elif distance < radius:
                    print("Point lies inside the circle.")
                else:
                    print("Point lies outside the circle.")
            else:
                print("Radius must be positive.")

        elif choice == "10":
            radius = float(input("Enter radius: "))
            arc = float(input("Enter arc length: "))

            if radius > 0 and 0 <= arc <= 2 * math.pi * radius:
                angle = math.degrees(arc / radius)
                print("Angle at Centre =", angle, "degrees")
            else:
                print("Enter valid radius and arc length.")

        elif choice == "11":
            print("Exiting Interactive Circle Geometry Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

interactivecirclegeometry()