import math

def aircraftobservationanalyzer():

    while True:
        print("\nAircraft Observation Analyzer:")
        print("1. Calculate Aircraft Height")
        print("2. Calculate Horizontal Distance")
        print("3. Calculate Slant Distance")
        print("4. Calculate Angle of Elevation")
        print("5. Calculate Aircraft Height from Two Observation Angles")
        print("6. Calculate Aircraft Height Difference")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter horizontal distance from aircraft: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if distance <= 0 or not 0 < angle < 90:
                print("Enter valid distance and angle.")
            else:
                height = distance * math.tan(math.radians(angle))
                print("Aircraft Height:", round(height, 4))

        elif choice == "2":
            height = float(input("Enter aircraft height: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if height <= 0 or not 0 < angle < 90:
                print("Enter valid height and angle.")
            else:
                distance = height / math.tan(math.radians(angle))
                print("Horizontal Distance:", round(distance, 4))

        elif choice == "3":
            height = float(input("Enter aircraft height: "))
            distance = float(input("Enter horizontal distance: "))

            if height <= 0 or distance < 0:
                print("Enter valid measurements.")
            else:
                slant_distance = math.sqrt(height ** 2 + distance ** 2)
                print("Slant Distance:", round(slant_distance, 4))

        elif choice == "4":
            height = float(input("Enter aircraft height: "))
            distance = float(input("Enter horizontal distance: "))

            if height <= 0 or distance <= 0:
                print("Enter positive measurements.")
            else:
                angle = math.degrees(math.atan(height / distance))
                print("Angle of Elevation:", round(angle, 4), "degrees")

        elif choice == "5":
            movement = float(input("Enter distance moved towards aircraft: "))
            angle1 = float(input("Enter initial angle of elevation: "))
            angle2 = float(input("Enter final angle of elevation: "))

            if movement <= 0 or not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter valid distance and angles.")
            elif angle1 >= angle2:
                print("Final angle must be greater than initial angle.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                height = movement * t1 * t2 / (t2 - t1)
                print("Aircraft Height:", round(height, 4))

        elif choice == "6":
            height1 = float(input("Enter first aircraft height: "))
            height2 = float(input("Enter second aircraft height: "))

            if height1 < 0 or height2 < 0:
                print("Enter non-negative heights.")
            else:
                difference = abs(height1 - height2)
                print("Height Difference:", round(difference, 4))

                if height1 > height2:
                    print("First observation has greater height.")
                elif height2 > height1:
                    print("Second observation has greater height.")
                else:
                    print("Both heights are equal.")

        elif choice == "7":
            print("Exiting Aircraft Observation Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

aircraftobservationanalyzer()