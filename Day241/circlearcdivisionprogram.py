import math

def circlearcdivisionprogram():

    while True:
        print("\nCircle Arc Division Program")
        print("1. Divide Arc into Equal Parts")
        print("2. Calculate Length of Each Arc")
        print("3. Calculate Angle of Each Arc")
        print("4. Divide Full Circle into Equal Parts")
        print("5. Divide Arc into Unequal Parts")
        print("6. Find Division Points Using Coordinates")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter circle radius: "))
            angle = float(input("Enter total arc angle in degrees: "))
            parts = int(input("Enter number of equal parts: "))

            if radius > 0 and 0 < angle <= 360 and parts > 0:
                total_length = (angle / 360) * 2 * math.pi * radius
                part_angle = angle / parts
                part_length = total_length / parts

                print("Total Arc Length:", round(total_length, 2))
                print("Angle of Each Part:", round(part_angle, 2), "degrees")
                print("Length of Each Part:", round(part_length, 2))

                for i in range(1, parts + 1):
                    print("Part", i, "- Start Angle:", round((i - 1) * part_angle, 2),
                          "End Angle:", round(i * part_angle, 2))
            else:
                print("Enter a positive radius, valid angle and positive number of parts.")

        elif choice == "2":
            arc_length = float(input("Enter total arc length: "))
            parts = int(input("Enter number of equal parts: "))

            if arc_length > 0 and parts > 0:
                part_length = arc_length / parts
                print("Length of Each Arc:", round(part_length, 2))
            else:
                print("Enter positive values.")

        elif choice == "3":
            angle = float(input("Enter total arc angle in degrees: "))
            parts = int(input("Enter number of equal parts: "))

            if 0 < angle <= 360 and parts > 0:
                part_angle = angle / parts
                print("Central Angle of Each Arc:", round(part_angle, 2), "degrees")
            else:
                print("Enter a valid angle and positive number of parts.")

        elif choice == "4":
            radius = float(input("Enter circle radius: "))
            parts = int(input("Enter number of equal divisions: "))

            if radius > 0 and parts > 0:
                circumference = 2 * math.pi * radius
                angle = 360 / parts
                arc_length = circumference / parts
                sector_area = math.pi * radius ** 2 / parts

                print("Circle Circumference:", round(circumference, 2))
                print("Angle of Each Division:", round(angle, 2), "degrees")
                print("Arc Length of Each Division:", round(arc_length, 2))
                print("Area of Each Sector:", round(sector_area, 2))
            else:
                print("Radius and number of divisions must be positive.")

        elif choice == "5":
            radius = float(input("Enter circle radius: "))
            angle = float(input("Enter total arc angle in degrees: "))
            parts = int(input("Enter number of parts: "))

            if radius > 0 and 0 < angle <= 360 and parts > 0:
                remaining_angle = angle

                for i in range(1, parts + 1):
                    print("Remaining Angle:", round(remaining_angle, 2))
                    part_angle = float(input(f"Enter angle for part {i}: "))

                    if part_angle <= 0 or part_angle > remaining_angle:
                        print("Invalid division angle.")
                        break

                    part_length = (part_angle / 360) * 2 * math.pi * radius
                    remaining_angle -= part_angle

                    print("Part", i, "Arc Length:", round(part_length, 2))

                print("Unallocated Angle:", round(remaining_angle, 2), "degrees")

                if math.isclose(remaining_angle, 0, abs_tol=1e-8):
                    print("Entire arc has been divided.")
                else:
                    print("Arc division is incomplete.")
            else:
                print("Enter valid radius, angle and number of parts.")

        elif choice == "6":
            cx = float(input("Enter circle centre X-coordinate: "))
            cy = float(input("Enter circle centre Y-coordinate: "))
            radius = float(input("Enter circle radius: "))
            angle = float(input("Enter total arc angle in degrees: "))
            start_angle = float(input("Enter starting angle in degrees: "))
            parts = int(input("Enter number of equal parts: "))

            if radius > 0 and 0 < angle <= 360 and parts > 0:
                step = angle / parts

                print("Division Points (Counterclockwise):")

                for i in range(parts + 1):
                    current_angle = start_angle + i * step
                    radian = math.radians(current_angle)

                    x = cx + radius * math.cos(radian)
                    y = cy + radius * math.sin(radian)

                    print("Point", i + 1,
                          "- Angle:", round(current_angle % 360, 2),
                          "- Coordinates:", (round(x, 2), round(y, 2)))
            else:
                print("Enter valid radius, angle and number of parts.")

        elif choice == "7":
            print("Exiting Circle Arc Division Program.")
            break

        else:
            print("Invalid choice. Please try again.")

circlearcdivisionprogram()