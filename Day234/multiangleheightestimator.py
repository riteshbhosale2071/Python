import math

def multiangleheightestimator():

    while True:
        print("\nMulti-Angle Height Estimator:")
        print("1. Calculate Height Using One Angle")
        print("2. Calculate Height Using Multiple Angles")
        print("3. Calculate Distance Using Known Height")
        print("4. Calculate Height Difference Between Two Objects")
        print("5. Compare Height Estimates at Different Angles")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter horizontal distance from object: "))
            angle = float(input("Enter angle of elevation in degrees: "))
            eye_height = float(input("Enter observer eye height: "))

            if distance < 0 or eye_height < 0 or not 0 < angle < 90:
                print("Enter valid distance, eye height and angle.")
            else:
                height = distance * math.tan(math.radians(angle))
                total_height = height + eye_height

                print("Height above eye level:", round(height, 4))
                print("Total Object Height:", round(total_height, 4))

        elif choice == "2":
            distance = float(input("Enter horizontal distance from object: "))
            eye_height = float(input("Enter observer eye height: "))
            n = int(input("Enter number of observation angles: "))

            if distance <= 0 or eye_height < 0 or n <= 0:
                print("Enter valid distance, eye height and number of angles.")
            else:
                heights = []

                for i in range(n):
                    angle = float(input("Enter angle " + str(i + 1) + " in degrees: "))

                    if not 0 < angle < 90:
                        print("Invalid angle. Enter an angle between 0 and 90.")
                        heights = []
                        break

                    height = distance * math.tan(math.radians(angle))
                    total_height = height + eye_height
                    heights.append(total_height)

                    print("Estimated Height:", round(total_height, 4))

                if heights:
                    average = sum(heights) / len(heights)
                    print("Average Estimated Height:", round(average, 4))

        elif choice == "3":
            height = float(input("Enter known height of object: "))
            angle = float(input("Enter angle of elevation in degrees: "))

            if height <= 0 or not 0 < angle < 90:
                print("Enter a positive height and valid angle.")
            else:
                distance = height / math.tan(math.radians(angle))
                print("Horizontal Distance:", round(distance, 4))

        elif choice == "4":
            distance = float(input("Enter horizontal distance: "))
            angle1 = float(input("Enter first angle of elevation: "))
            angle2 = float(input("Enter second angle of elevation: "))

            if distance <= 0 or not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter valid distance and angles.")
            else:
                height1 = distance * math.tan(math.radians(angle1))
                height2 = distance * math.tan(math.radians(angle2))

                difference = abs(height1 - height2)

                print("First Height:", round(height1, 4))
                print("Second Height:", round(height2, 4))
                print("Height Difference:", round(difference, 4))

        elif choice == "5":
            distance = float(input("Enter horizontal distance: "))
            n = int(input("Enter number of angles: "))

            if distance <= 0 or n <= 0:
                print("Enter valid distance and number of angles.")
            else:
                estimates = []

                for i in range(n):
                    angle = float(input("Enter angle " + str(i + 1) + ": "))

                    if not 0 < angle < 90:
                        print("Invalid angle.")
                        estimates = []
                        break

                    height = distance * math.tan(math.radians(angle))
                    estimates.append(height)

                    print("Height at angle", angle, "degrees:",
                          round(height, 4))

                if estimates:
                    print("Minimum Height:", round(min(estimates), 4))
                    print("Maximum Height:", round(max(estimates), 4))
                    print("Average Height:", round(sum(estimates) / n, 4))

        elif choice == "6":
            print("Exiting Multi-Angle Height Estimator.")
            break

        else:
            print("Invalid choice. Please try again.")

multiangleheightestimator()