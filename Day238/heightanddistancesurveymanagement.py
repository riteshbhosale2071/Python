import math

def heightanddistancesurveymanagement():

    while True:
        print("\nHeight and Distance Survey Management System")
        print("1. Calculate Height of an Object")
        print("2. Calculate Distance from an Object")
        print("3. Calculate Angle of Elevation")
        print("4. Calculate Angle of Depression")
        print("5. Calculate Height Using Two Observation Points")
        print("6. Calculate Distance Using Two Observation Points")
        print("7. Calculate Survey Measurements")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter horizontal distance: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if distance > 0 and 0 < angle < 90:
                height = distance * math.tan(math.radians(angle))
                print("Height of object:", round(height, 2))
            else:
                print("Enter positive distance and angle between 0 and 90.")

        elif choice == "2":
            height = float(input("Enter height of object: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if height > 0 and 0 < angle < 90:
                distance = height / math.tan(math.radians(angle))
                print("Horizontal distance:", round(distance, 2))
            else:
                print("Enter positive height and angle between 0 and 90.")

        elif choice == "3":
            height = float(input("Enter height of object: "))
            distance = float(input("Enter horizontal distance: "))

            if height > 0 and distance > 0:
                angle = math.degrees(math.atan(height / distance))
                print("Angle of elevation:", round(angle, 2), "degrees")
            else:
                print("Height and distance must be positive.")

        elif choice == "4":
            height = float(input("Enter height difference: "))
            distance = float(input("Enter horizontal distance: "))

            if height > 0 and distance > 0:
                angle = math.degrees(math.atan(height / distance))
                print("Angle of depression:", round(angle, 2), "degrees")
            else:
                print("Height and distance must be positive.")

        elif choice == "5":
            distance_between = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter smaller angle at farther point: "))
            angle2 = float(input("Enter larger angle at nearer point: "))

            if (distance_between > 0 and 0 < angle1 < angle2 < 90):
                a = math.tan(math.radians(angle1))
                b = math.tan(math.radians(angle2))

                height = distance_between * a * b / (b - a)
                print("Height of object:", round(height, 2))
            else:
                print("Enter valid distance and angles.")

        elif choice == "6":
            height = float(input("Enter height of object: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if height > 0 and 0 < angle < 90:
                distance = height / math.tan(math.radians(angle))
                print("Distance from observation point:", round(distance, 2))
            else:
                print("Enter positive height and angle between 0 and 90.")

        elif choice == "7":
            height = float(input("Enter measured height: "))
            distance = float(input("Enter measured horizontal distance: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if height > 0 and distance > 0 and 0 < angle < 90:
                calculated_height = distance * math.tan(math.radians(angle))
                difference = abs(height - calculated_height)

                print("Measured Height:", round(height, 2))
                print("Calculated Height:", round(calculated_height, 2))
                print("Measurement Difference:", round(difference, 2))

                if math.isclose(height, calculated_height, rel_tol=1e-5):
                    print("Survey Result: Measurements Match")
                else:
                    print("Survey Result: Measurements Do Not Match")
            else:
                print("Enter valid positive measurements and angle.")

        elif choice == "8":
            print("Exiting Height and Distance Survey Management System.")
            break

        else:
            print("Invalid choice. Please try again.")

heightanddistancesurveymanagement()