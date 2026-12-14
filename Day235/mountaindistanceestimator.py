import math

def mountaindistanceestimator():

    while True:
        print("\nMountain Distance Estimator:")
        print("1. Calculate Mountain Height")
        print("2. Calculate Horizontal Distance to Mountain")
        print("3. Calculate Slant Distance")
        print("4. Calculate Angle of Elevation")
        print("5. Estimate Distance Using Two Observation Angles")
        print("6. Calculate Mountain Height from Multiple Angles")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter horizontal distance from mountain: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if distance <= 0 or not 0 < angle < 90:
                print("Enter valid distance and angle.")
            else:
                height = distance * math.tan(math.radians(angle))
                print("Estimated Mountain Height:", round(height, 4))

        elif choice == "2":
            height = float(input("Enter mountain height: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if height <= 0 or not 0 < angle < 90:
                print("Enter valid height and angle.")
            else:
                distance = height / math.tan(math.radians(angle))
                print("Horizontal Distance:", round(distance, 4))

        elif choice == "3":
            height = float(input("Enter mountain height: "))
            distance = float(input("Enter horizontal distance: "))

            if height <= 0 or distance < 0:
                print("Enter valid measurements.")
            else:
                slant_distance = math.sqrt(height ** 2 + distance ** 2)
                print("Slant Distance:", round(slant_distance, 4))

        elif choice == "4":
            height = float(input("Enter mountain height: "))
            distance = float(input("Enter horizontal distance: "))

            if height <= 0 or distance <= 0:
                print("Enter positive measurements.")
            else:
                angle = math.degrees(math.atan(height / distance))
                print("Angle of Elevation:", round(angle, 4), "degrees")

        elif choice == "5":
            movement = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter first angle of elevation: "))
            angle2 = float(input("Enter second angle of elevation: "))

            if movement <= 0 or not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter valid distance and angles.")
            elif angle1 == angle2:
                print("Angles must be different.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                if t1 > t2:
                    t1, t2 = t2, t1

                distance = movement * t1 / (t2 - t1)
                height = distance * t2

                print("Distance from nearer observation point:", round(distance, 4))
                print("Estimated Mountain Height:", round(height, 4))

        elif choice == "6":
            distance = float(input("Enter horizontal distance from mountain: "))
            n = int(input("Enter number of observation angles: "))

            if distance <= 0 or n <= 0:
                print("Enter valid distance and number of angles.")
            else:
                heights = []

                for i in range(n):
                    angle = float(input("Enter angle " + str(i + 1) + ": "))

                    if not 0 < angle < 90:
                        print("Invalid angle. Enter between 0 and 90 degrees.")
                        heights = []
                        break

                    height = distance * math.tan(math.radians(angle))
                    heights.append(height)

                    print("Estimated Height:", round(height, 4))

                if heights:
                    average = sum(heights) / len(heights)
                    print("Average Estimated Height:", round(average, 4))

        elif choice == "7":
            print("Exiting Mountain Distance Estimator.")
            break

        else:
            print("Invalid choice. Please try again.")

mountaindistanceestimator()