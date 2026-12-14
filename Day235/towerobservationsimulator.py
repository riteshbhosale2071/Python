import math

def towerobservationsimulator():

    while True:
        print("\nTower Observation Simulator:")
        print("1. Calculate Tower Height Using Angle of Elevation")
        print("2. Calculate Distance from Tower")
        print("3. Calculate Slant Distance")
        print("4. Calculate Angle of Elevation")
        print("5. Calculate Tower Height Using Two Observation Points")
        print("6. Compare Tower Heights")
        print("7. Calculate Height Using Multiple Angles")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter horizontal distance from tower: "))
            angle = float(input("Enter angle of elevation: "))
            eye_height = float(input("Enter observer eye height: "))

            if distance <= 0 or eye_height < 0 or not 0 < angle < 90:
                print("Enter valid measurements.")
            else:
                height = distance * math.tan(math.radians(angle))
                total_height = height + eye_height

                print("Height above eye level:", round(height, 4))
                print("Tower Height:", round(total_height, 4))

        elif choice == "2":
            height = float(input("Enter tower height above observer level: "))
            angle = float(input("Enter angle of elevation: "))

            if height <= 0 or not 0 < angle < 90:
                print("Enter valid height and angle.")
            else:
                distance = height / math.tan(math.radians(angle))
                print("Horizontal Distance:", round(distance, 4))

        elif choice == "3":
            height = float(input("Enter tower height above observer level: "))
            distance = float(input("Enter horizontal distance: "))

            if height <= 0 or distance < 0:
                print("Enter valid measurements.")
            else:
                slant_distance = math.sqrt(height ** 2 + distance ** 2)
                print("Slant Distance:", round(slant_distance, 4))

        elif choice == "4":
            height = float(input("Enter tower height above observer level: "))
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
            eye_height = float(input("Enter observer eye height: "))

            if movement <= 0 or eye_height < 0:
                print("Enter valid distance and eye height.")
            elif not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter angles between 0 and 90 degrees.")
            elif angle1 == angle2:
                print("Angles must be different.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                height = movement * t1 * t2 / abs(t2 - t1)
                total_height = height + eye_height

                print("Height above eye level:", round(height, 4))
                print("Tower Height:", round(total_height, 4))

        elif choice == "6":
            height1 = float(input("Enter first tower height: "))
            height2 = float(input("Enter second tower height: "))

            if height1 <= 0 or height2 <= 0:
                print("Enter positive tower heights.")
            else:
                difference = abs(height1 - height2)

                print("First Tower Height:", height1)
                print("Second Tower Height:", height2)
                print("Height Difference:", round(difference, 4))

                if height1 > height2:
                    print("First tower is taller.")
                elif height2 > height1:
                    print("Second tower is taller.")
                else:
                    print("Both towers have equal heights.")

        elif choice == "7":
            distance = float(input("Enter horizontal distance from tower: "))
            eye_height = float(input("Enter observer eye height: "))
            n = int(input("Enter number of observation angles: "))

            if distance <= 0 or eye_height < 0 or n <= 0:
                print("Enter valid measurements.")
            else:
                heights = []

                for i in range(n):
                    angle = float(input("Enter angle " + str(i + 1) + ": "))

                    if not 0 < angle < 90:
                        print("Invalid angle.")
                        heights = []
                        break

                    height = distance * math.tan(math.radians(angle))
                    total_height = height + eye_height
                    heights.append(total_height)

                    print("Estimated Tower Height:", round(total_height, 4))

                if heights:
                    average = sum(heights) / len(heights)
                    print("Average Tower Height:", round(average, 4))

        elif choice == "8":
            print("Exiting Tower Observation Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

towerobservationsimulator()