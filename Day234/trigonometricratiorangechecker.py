import math

def trigonometricratiorangechecker():

    while True:
        print("\nTrigonometric Ratio Range Checker:")
        print("1. Check Sine Value")
        print("2. Check Cosine Value")
        print("3. Check Tangent Value")
        print("4. Check Cosecant Value")
        print("5. Check Secant Value")
        print("6. Check Cotangent Value")
        print("7. Display All Trigonometric Ratio Ranges")
        print("8. Check All Ratios for an Angle")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            value = float(input("Enter sine value: "))

            if -1 <= value <= 1:
                print("Valid sine value.")
            else:
                print("Invalid sine value. Range is -1 to 1.")

        elif choice == "2":
            value = float(input("Enter cosine value: "))

            if -1 <= value <= 1:
                print("Valid cosine value.")
            else:
                print("Invalid cosine value. Range is -1 to 1.")

        elif choice == "3":
            value = float(input("Enter tangent value: "))

            print("Valid tangent value. Range is all real numbers.")

        elif choice == "4":
            value = float(input("Enter cosecant value: "))

            if abs(value) >= 1:
                print("Valid cosecant value.")
            else:
                print("Invalid cosecant value. Absolute value must be at least 1.")

        elif choice == "5":
            value = float(input("Enter secant value: "))

            if abs(value) >= 1:
                print("Valid secant value.")
            else:
                print("Invalid secant value. Absolute value must be at least 1.")

        elif choice == "6":
            value = float(input("Enter cotangent value: "))

            print("Valid cotangent value. Range is all real numbers.")

        elif choice == "7":
            print("\nTrigonometric Ratio Ranges:")
            print("Sine      : -1 to 1")
            print("Cosine    : -1 to 1")
            print("Tangent   : All real numbers")
            print("Cosecant  : (-infinity, -1] or [1, infinity)")
            print("Secant    : (-infinity, -1] or [1, infinity)")
            print("Cotangent : All real numbers")

        elif choice == "8":
            angle = float(input("Enter angle in degrees: "))
            radians = math.radians(angle)

            sine = math.sin(radians)
            cosine = math.cos(radians)

            print("\nTrigonometric Ratios:")

            print("Sine:", round(sine, 4))
            print("Cosine:", round(cosine, 4))

            if abs(cosine) < 1e-10:
                print("Tangent: Undefined")
                print("Secant: Undefined")
            else:
                print("Tangent:", round(sine / cosine, 4))
                print("Secant:", round(1 / cosine, 4))

            if abs(sine) < 1e-10:
                print("Cosecant: Undefined")
                print("Cotangent: Undefined")
            else:
                print("Cosecant:", round(1 / sine, 4))
                print("Cotangent:", round(cosine / sine, 4))

        elif choice == "9":
            print("Exiting Trigonometric Ratio Range Checker.")
            break

        else:
            print("Invalid choice. Please try again.")

trigonometricratiorangechecker()