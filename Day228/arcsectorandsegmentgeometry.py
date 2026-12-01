def arcsectorandsegmentgeometry():
    import math

    while True:
        print("\nARC, SECTOR AND SEGMENT GEOMETRY ANALYZER")
        print("1. Calculate arc length")
        print("2. Calculate sector area")
        print("3. Calculate sector perimeter")
        print("4. Calculate chord length")
        print("5. Calculate minor segment area")
        print("6. Calculate major segment area")
        print("7. Calculate radius from arc length")
        print("8. Calculate radius from sector area")
        print("9. Calculate central angle")
        print("10. Analyze complete circle geometry")
        print("11. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice in ("1", "2", "3", "4", "5", "6", "10"):
                radius = float(input("Enter circle radius: "))
                angle = float(input("Enter central angle in degrees: "))

                if radius <= 0 or not 0 < angle <= 360:
                    raise ValueError("Radius must be positive and angle must be between 0 and 360.")

                theta = math.radians(angle)
                circumference = 2 * math.pi * radius
                arc = radius * theta
                sector = 0.5 * radius ** 2 * theta
                chord = 2 * radius * math.sin(theta / 2)
                minor_angle = min(theta, 2 * math.pi - theta)
                minor_sector = 0.5 * radius ** 2 * minor_angle
                triangle_area = 0.5 * radius ** 2 * math.sin(minor_angle)
                minor_segment = max(0, minor_sector - triangle_area)
                major_segment = math.pi * radius ** 2 - minor_segment

                if choice == "1":
                    print("Arc length =", arc)

                elif choice == "2":
                    print("Sector area =", sector)

                elif choice == "3":
                    print("Sector perimeter =", arc + 2 * radius)

                elif choice == "4":
                    print("Chord length =", chord)

                elif choice == "5":
                    print("Minor segment area =", minor_segment)

                elif choice == "6":
                    print("Major segment area =", major_segment)

                else:
                    print("\nCOMPLETE CIRCLE GEOMETRY REPORT")
                    print("Radius =", radius)
                    print("Diameter =", 2 * radius)
                    print("Circumference =", circumference)
                    print("Central angle =", angle, "degrees")
                    print("Arc length =", arc)
                    print("Sector area =", sector)
                    print("Sector perimeter =", arc + 2 * radius)
                    print("Chord length =", chord)
                    print("Minor segment area =", minor_segment)
                    print("Major segment area =", major_segment)
                    print("Circle area =", math.pi * radius ** 2)

            elif choice == "7":
                arc = float(input("Enter arc length: "))
                angle = float(input("Enter central angle in degrees: "))
                if arc <= 0 or not 0 < angle <= 360:
                    raise ValueError("Arc length must be positive and angle must be between 0 and 360.")
                radius = arc / math.radians(angle)
                print("Radius =", radius)

            elif choice == "8":
                area = float(input("Enter sector area: "))
                angle = float(input("Enter central angle in degrees: "))
                if area <= 0 or not 0 < angle <= 360:
                    raise ValueError("Area must be positive and angle must be between 0 and 360.")
                radius = math.sqrt(2 * area / math.radians(angle))
                print("Radius =", radius)

            elif choice == "9":
                radius = float(input("Enter circle radius: "))
                arc = float(input("Enter arc length: "))
                if radius <= 0 or arc < 0 or arc > 2 * math.pi * radius:
                    raise ValueError("Invalid radius or arc length.")
                angle = math.degrees(arc / radius)
                print("Central angle =", angle, "degrees")

            elif choice == "11":
                print("Geometry analyzer closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

arcsectorandsegmentgeometry()