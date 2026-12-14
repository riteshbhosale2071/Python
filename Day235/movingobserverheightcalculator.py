import math

def movingobserverheightcalculator():

    while True:
        print("\nMoving Observer Height Calculator:")
        print("1. Calculate Height Using Two Observer Positions")
        print("2. Calculate Height When Observer Moves Towards Object")
        print("3. Calculate Height When Observer Moves Away from Object")
        print("4. Calculate Distance Between Two Observer Positions")
        print("5. Calculate Height Using Initial and Final Angles")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter distance between observer positions: "))
            angle1 = float(input("Enter first angle of elevation: "))
            angle2 = float(input("Enter second angle of elevation: "))

            if distance <= 0 or not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter valid distance and angles.")
            elif angle1 == angle2:
                print("Angles must be different.")
            else:
                a1 = math.tan(math.radians(angle1))
                a2 = math.tan(math.radians(angle2))

                if a2 <= a1:
                    print("Second angle must be greater than first angle.")
                else:
                    height = distance * a1 * a2 / (a2 - a1)
                    print("Estimated Object Height:", round(height, 4))

        elif choice == "2":
            distance = float(input("Enter initial distance from object: "))
            movement = float(input("Enter distance moved towards object: "))
            angle = float(input("Enter initial angle of elevation: "))

            if distance <= 0 or movement <= 0 or movement >= distance:
                print("Enter valid distances.")
            elif not 0 < angle < 90:
                print("Enter an angle between 0 and 90 degrees.")
            else:
                height = (distance - movement) * math.tan(math.radians(angle))
                print("Estimated Object Height:", round(height, 4))

        elif choice == "3":
            distance = float(input("Enter initial distance from object: "))
            movement = float(input("Enter distance moved away from object: "))
            angle = float(input("Enter final angle of elevation: "))

            if distance <= 0 or movement <= 0:
                print("Enter positive distances.")
            elif not 0 < angle < 90:
                print("Enter an angle between 0 and 90 degrees.")
            else:
                height = (distance + movement) * math.tan(math.radians(angle))
                print("Estimated Object Height:", round(height, 4))

        elif choice == "4":
            x1 = float(input("Enter first observer X coordinate: "))
            y1 = float(input("Enter first observer Y coordinate: "))
            x2 = float(input("Enter second observer X coordinate: "))
            y2 = float(input("Enter second observer Y coordinate: "))

            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            print("Distance Between Observer Positions:", round(distance, 4))

        elif choice == "5":
            distance = float(input("Enter distance between observer positions: "))
            angle1 = float(input("Enter initial angle of elevation: "))
            angle2 = float(input("Enter final angle of elevation: "))

            if distance <= 0 or not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter valid distance and angles.")
            elif angle1 == angle2:
                print("Angles must be different.")
            else:
                a1 = math.tan(math.radians(angle1))
                a2 = math.tan(math.radians(angle2))

                if a2 <= a1:
                    print("Final angle must be greater than initial angle.")
                else:
                    height = distance * a1 * a2 / (a2 - a1)
                    print("Estimated Object Height:", round(height, 4))

        elif choice == "6":
            print("Exiting Moving Observer Height Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

movingobserverheightcalculator()