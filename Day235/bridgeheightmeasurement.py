import math

def bridgeheightmeasurement():

    while True:
        print("\nBridge Height Measurement System:")
        print("1. Calculate Bridge Height Using Angle of Elevation")
        print("2. Calculate Horizontal Distance")
        print("3. Calculate Slant Distance")
        print("4. Calculate Height Using Two Observation Points")
        print("5. Calculate Height Using Multiple Angles")
        print("6. Calculate Bridge Height Difference")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter horizontal distance from bridge: "))
            angle = float(input("Enter angle of elevation in degrees: "))
            eye_height = float(input("Enter observer eye height: "))

            if distance <= 0 or eye_height < 0 or not 0 < angle < 90:
                print("Enter valid measurements.")
            else:
                height = distance * math.tan(math.radians(angle))
                total_height = height + eye_height

                print("Height above eye level:", round(height, 4))
                print("Bridge Height:", round(total_height, 4))

        elif choice == "2":
            height = float(input("Enter bridge height above observer level: "))
            angle = float(input("Enter angle of elevation: "))

            if height <= 0 or not 0 < angle < 90:
                print("Enter valid height and angle.")
            else:
                distance = height / math.tan(math.radians(angle))
                print("Horizontal Distance:", round(distance, 4))

        elif choice == "3":
            height = float(input("Enter bridge height above observer level: "))
            distance = float(input("Enter horizontal distance: "))

            if height <= 0 or distance < 0:
                print("Enter valid measurements.")
            else:
                slant_distance = math.sqrt(height ** 2 + distance ** 2)
                print("Slant Distance:", round(slant_distance, 4))

        elif choice == "4":
            movement = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter first angle of elevation: "))
            angle2 = float(input("Enter second angle of elevation: "))
            eye_height = float(input("Enter observer eye height: "))

            if movement <= 0 or eye_height < 0:
                print("Enter valid distances and eye height.")
            elif not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter angles between 0 and 90 degrees.")
            elif angle1 == angle2:
                print("Angles must be different.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                if t1 > t2:
                    t1, t2 = t2, t1

                height = movement * t1 * t2 / (t2 - t1)
                total_height = height + eye_height

                print("Height above eye level:", round(height, 4))
                print("Bridge Height:", round(total_height, 4))

        elif choice == "5":
            distance = float(input("Enter horizontal distance from bridge: "))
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

                    print("Estimated Bridge Height:", round(total_height, 4))

                if heights:
                    average = sum(heights) / len(heights)
                    print("Average Bridge Height:", round(average, 4))

        elif choice == "6":
            height1 = float(input("Enter first measured bridge height: "))
            height2 = float(input("Enter second measured bridge height: "))

            if height1 < 0 or height2 < 0:
                print("Enter non-negative heights.")
            else:
                difference = abs(height1 - height2)

                print("First Measurement:", height1)
                print("Second Measurement:", height2)
                print("Height Difference:", round(difference, 4))

        elif choice == "7":
            print("Exiting Bridge Height Measurement System.")
            break

        else:
            print("Invalid choice. Please try again.")

bridgeheightmeasurement()