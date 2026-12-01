def heightanddistancesurveyapp():
    import math

    while True:
        print("\nHEIGHT AND DISTANCE SURVEY APPLICATION")
        print("1. Calculate height using angle of elevation")
        print("2. Calculate horizontal distance")
        print("3. Calculate distance to an object")
        print("4. Calculate height using angle of depression")
        print("5. Calculate building height with observer height")
        print("6. Calculate tower height using shadow")
        print("7. Calculate distance between two observation points")
        print("8. Calculate height and distance survey report")
        print("9. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                distance = float(input("Enter horizontal distance: "))
                angle = float(input("Enter angle of elevation: "))
                if distance <= 0 or not 0 < angle < 90:
                    raise ValueError("Distance must be positive and angle between 0 and 90.")
                height = distance * math.tan(math.radians(angle))
                print("Object height above observer level =", height)

            elif choice == "2":
                height = float(input("Enter vertical height: "))
                angle = float(input("Enter angle of elevation: "))
                if height <= 0 or not 0 < angle < 90:
                    raise ValueError("Height must be positive and angle between 0 and 90.")
                distance = height / math.tan(math.radians(angle))
                print("Horizontal distance =", distance)

            elif choice == "3":
                height = float(input("Enter vertical height: "))
                angle = float(input("Enter angle of elevation: "))
                if height <= 0 or not 0 < angle < 90:
                    raise ValueError("Height must be positive and angle between 0 and 90.")
                distance = height / math.sin(math.radians(angle))
                print("Direct distance to object =", distance)

            elif choice == "4":
                height = float(input("Enter vertical height difference: "))
                angle = float(input("Enter angle of depression: "))
                if height <= 0 or not 0 < angle < 90:
                    raise ValueError("Height must be positive and angle between 0 and 90.")
                distance = height / math.tan(math.radians(angle))
                print("Horizontal distance =", distance)

            elif choice == "5":
                distance = float(input("Enter horizontal distance from building: "))
                angle = float(input("Enter angle of elevation: "))
                observer = float(input("Enter observer's eye height: "))
                if distance <= 0 or observer < 0 or not 0 < angle < 90:
                    raise ValueError("Invalid distance, observer height, or angle.")
                relative_height = distance * math.tan(math.radians(angle))
                total_height = relative_height + observer
                print("Height above observer level =", relative_height)
                print("Total building height =", total_height)

            elif choice == "6":
                shadow = float(input("Enter shadow length: "))
                angle = float(input("Enter angle of elevation of sun: "))
                if shadow <= 0 or not 0 < angle < 90:
                    raise ValueError("Shadow must be positive and angle between 0 and 90.")
                height = shadow * math.tan(math.radians(angle))
                print("Tower height =", height)

            elif choice == "7":
                distance1 = float(input("Enter first observation point distance: "))
                distance2 = float(input("Enter second observation point distance: "))
                if distance1 < 0 or distance2 < 0:
                    raise ValueError("Distances cannot be negative.")
                print("Distance between observation points =", abs(distance1 - distance2))

            elif choice == "8":
                distance = float(input("Enter horizontal distance: "))
                angle = float(input("Enter angle of elevation: "))
                observer = float(input("Enter observer eye height: "))
                if distance <= 0 or observer < 0 or not 0 < angle < 90:
                    raise ValueError("Invalid survey measurements.")
                height_difference = distance * math.tan(math.radians(angle))
                total_height = height_difference + observer
                direct_distance = distance / math.cos(math.radians(angle))

                print("\nHEIGHT AND DISTANCE SURVEY REPORT")
                print("Horizontal distance:", distance)
                print("Angle of elevation:", angle, "degrees")
                print("Observer eye height:", observer)
                print("Height above observer:", height_difference)
                print("Total object height:", total_height)
                print("Direct line-of-sight distance:", direct_distance)

            elif choice == "9":
                print("Survey application closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

heightanddistancesurveyapp()