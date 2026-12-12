def trigonometricratiotablevalidator():
    import math

    while True:
        print("\nTrigonometric Ratio Table Validator:")
        print("1. Display Trigonometric Ratio Table")
        print("2. Validate Sine Values")
        print("3. Validate Cosine Values")
        print("4. Validate Tangent Values")
        print("5. Validate All Trigonometric Ratios")
        print("6. Calculate Missing Trigonometric Ratio")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nAngle     Sin       Cos       Tan")
            for angle in [0, 30, 45, 60, 90]:
                radians = math.radians(angle)
                sine = math.sin(radians)
                cosine = math.cos(radians)

                if angle == 90:
                    tangent = "Undefined"
                else:
                    tangent = round(math.tan(radians), 4)

                print(angle, "     ", round(sine, 4), "   ",
                      round(cosine, 4), "   ", tangent)

        elif choice == "2":
            angle = float(input("Enter angle in degrees: "))
            value = float(input("Enter sine value to validate: "))

            if angle < 0 or angle > 90:
                print("Enter an angle between 0 and 90 degrees.")
            else:
                actual = math.sin(math.radians(angle))

                if math.isclose(actual, value, abs_tol=0.001):
                    print("Sine value is correct.")
                else:
                    print("Sine value is incorrect.")
                    print("Correct Value:", round(actual, 4))

        elif choice == "3":
            angle = float(input("Enter angle in degrees: "))
            value = float(input("Enter cosine value to validate: "))

            if angle < 0 or angle > 90:
                print("Enter an angle between 0 and 90 degrees.")
            else:
                actual = math.cos(math.radians(angle))

                if math.isclose(actual, value, abs_tol=0.001):
                    print("Cosine value is correct.")
                else:
                    print("Cosine value is incorrect.")
                    print("Correct Value:", round(actual, 4))

        elif choice == "4":
            angle = float(input("Enter angle in degrees: "))
            value = float(input("Enter tangent value to validate: "))

            if angle < 0 or angle >= 90:
                print("Enter an angle from 0 up to but not including 90 degrees.")
            else:
                actual = math.tan(math.radians(angle))

                if math.isclose(actual, value, abs_tol=0.001):
                    print("Tangent value is correct.")
                else:
                    print("Tangent value is incorrect.")
                    print("Correct Value:", round(actual, 4))

        elif choice == "5":
            angle = float(input("Enter angle in degrees: "))
            sine = float(input("Enter sine value: "))
            cosine = float(input("Enter cosine value: "))
            tangent = input("Enter tangent value (or Undefined): ")

            if angle < 0 or angle > 90:
                print("Enter an angle between 0 and 90 degrees.")
            else:
                radians = math.radians(angle)
                actual_sin = math.sin(radians)
                actual_cos = math.cos(radians)

                sin_valid = math.isclose(sine, actual_sin, abs_tol=0.001)
                cos_valid = math.isclose(cosine, actual_cos, abs_tol=0.001)

                if angle == 90:
                    tan_valid = tangent.lower() == "undefined"
                else:
                    actual_tan = math.tan(radians)
                    try:
                        tan_valid = math.isclose(
                            float(tangent), actual_tan, abs_tol=0.001
                        )
                    except ValueError:
                        tan_valid = False

                print("Sine:", "Correct" if sin_valid else "Incorrect")
                print("Cosine:", "Correct" if cos_valid else "Incorrect")
                print("Tangent:", "Correct" if tan_valid else "Incorrect")

                if sin_valid and cos_valid and tan_valid:
                    print("All trigonometric ratios are correct.")
                else:
                    print("Some trigonometric ratios are incorrect.")

        elif choice == "6":
            angle = float(input("Enter angle in degrees: "))

            if angle < 0 or angle > 90:
                print("Enter an angle between 0 and 90 degrees.")
            else:
                radians = math.radians(angle)

                print("1. Calculate Sine")
                print("2. Calculate Cosine")
                print("3. Calculate Tangent")

                option = input("Enter ratio choice: ")

                if option == "1":
                    print("Sine:", round(math.sin(radians), 4))
                elif option == "2":
                    print("Cosine:", round(math.cos(radians), 4))
                elif option == "3":
                    if angle == 90:
                        print("Tangent is undefined.")
                    else:
                        print("Tangent:", round(math.tan(radians), 4))
                else:
                    print("Invalid ratio choice.")

        elif choice == "7":
            print("Exiting Trigonometric Ratio Table Validator.")
            break

        else:
            print("Invalid choice. Please try again.")

trigonometricratiotablevalidator()