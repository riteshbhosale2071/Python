import math

def trigonometricequationsolution():

    while True:
        print("\nTrigonometric Equation Solution Finder:")
        print("1. Solve sin(x) = a")
        print("2. Solve cos(x) = a")
        print("3. Solve tan(x) = a")
        print("4. Solve sin(x) = cos(x)")
        print("5. Solve sin(x) = 0")
        print("6. Solve cos(x) = 0")
        print("7. Solve tan(x) = 0")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter value of a (-1 to 1): "))

            if -1 <= a <= 1:
                angle = math.degrees(math.asin(a))
                x1 = angle % 360
                x2 = (180 - angle) % 360

                print("Solutions between 0 and 360 degrees:")
                print(round(x1, 4), "degrees")

                if not math.isclose(x1, x2, abs_tol=1e-9):
                    print(round(x2, 4), "degrees")
            else:
                print("No real solution exists.")

        elif choice == "2":
            a = float(input("Enter value of a (-1 to 1): "))

            if -1 <= a <= 1:
                angle = math.degrees(math.acos(a))
                x1 = angle
                x2 = 360 - angle

                print("Solutions between 0 and 360 degrees:")
                print(round(x1, 4), "degrees")

                if not math.isclose(x1, x2, abs_tol=1e-9):
                    print(round(x2, 4), "degrees")
            else:
                print("No real solution exists.")

        elif choice == "3":
            a = float(input("Enter value of a: "))

            angle = math.degrees(math.atan(a))
            x = angle % 180

            print("Solution between 0 and 360 degrees:")
            print(round(x, 4), "degrees")
            print("General Solution: x =", round(angle, 4),
                  "+ n * 180 degrees")

        elif choice == "4":
            print("sin(x) = cos(x)")
            print("Solutions: x = 45 + n * 180 degrees")
            print("Solutions between 0 and 360 degrees:")
            print("45 degrees")
            print("225 degrees")

        elif choice == "5":
            print("sin(x) = 0")
            print("General Solution: x = n * 180 degrees")
            print("Solutions between 0 and 360 degrees:")
            print("0, 180, 360 degrees")

        elif choice == "6":
            print("cos(x) = 0")
            print("General Solution: x = 90 + n * 180 degrees")
            print("Solutions between 0 and 360 degrees:")
            print("90, 270 degrees")

        elif choice == "7":
            print("tan(x) = 0")
            print("General Solution: x = n * 180 degrees")
            print("Solutions between 0 and 360 degrees:")
            print("0, 180, 360 degrees")

        elif choice == "8":
            print("Exiting Trigonometric Equation Solution Finder.")
            break

        else:
            print("Invalid choice. Please try again.")

trigonometricequationsolution()