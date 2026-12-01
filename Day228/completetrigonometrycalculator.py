def completetrigonometrycalculator():
    import math

    while True:
        print("\nCOMPLETE TRIGONOMETRY CALCULATOR")
        print("1. Calculate sin, cos and tan")
        print("2. Calculate cosec, sec and cot")
        print("3. Calculate inverse trigonometric functions")
        print("4. Convert degrees to radians")
        print("5. Convert radians to degrees")
        print("6. Calculate missing side of a right triangle")
        print("7. Calculate missing angle of a right triangle")
        print("8. Calculate all sides and angles of a right triangle")
        print("9. Verify trigonometric identities")
        print("10. Display standard trigonometric values")
        print("11. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                angle = float(input("Enter angle in degrees: "))
                rad = math.radians(angle)
                print("sin =", math.sin(rad))
                print("cos =", math.cos(rad))
                if abs(math.cos(rad)) < 1e-10:
                    print("tan = Undefined")
                else:
                    print("tan =", math.tan(rad))

            elif choice == "2":
                angle = float(input("Enter angle in degrees: "))
                rad = math.radians(angle)
                s, c = math.sin(rad), math.cos(rad)
                print("cosec =", "Undefined" if abs(s) < 1e-10 else 1 / s)
                print("sec =", "Undefined" if abs(c) < 1e-10 else 1 / c)
                print("cot =", "Undefined" if abs(s) < 1e-10 else c / s)

            elif choice == "3":
                value = float(input("Enter a value between -1 and 1: "))
                if not -1 <= value <= 1:
                    raise ValueError("Value must be between -1 and 1.")
                print("sin inverse =", math.degrees(math.asin(value)), "degrees")
                print("cos inverse =", math.degrees(math.acos(value)), "degrees")
                print("tan inverse =", math.degrees(math.atan(value)), "degrees")

            elif choice == "4":
                degrees = float(input("Enter degrees: "))
                print("Radians =", math.radians(degrees))

            elif choice == "5":
                radians = float(input("Enter radians: "))
                print("Degrees =", math.degrees(radians))

            elif choice == "6":
                print("1. Find opposite side")
                print("2. Find adjacent side")
                print("3. Find hypotenuse")
                option = input("Choose an option: ")
                angle = float(input("Enter known angle in degrees: "))
                if not 0 < angle < 90:
                    raise ValueError("Angle must be between 0 and 90 degrees.")

                rad = math.radians(angle)

                if option == "1":
                    hyp = float(input("Enter hypotenuse: "))
                    if hyp <= 0:
                        raise ValueError("Side must be positive.")
                    print("Opposite side =", hyp * math.sin(rad))
                elif option == "2":
                    hyp = float(input("Enter hypotenuse: "))
                    if hyp <= 0:
                        raise ValueError("Side must be positive.")
                    print("Adjacent side =", hyp * math.cos(rad))
                elif option == "3":
                    opposite = float(input("Enter opposite side: "))
                    if opposite <= 0:
                        raise ValueError("Side must be positive.")
                    print("Hypotenuse =", opposite / math.sin(rad))
                else:
                    print("Invalid option.")

            elif choice == "7":
                opposite = float(input("Enter opposite side: "))
                adjacent = float(input("Enter adjacent side: "))
                if opposite <= 0 or adjacent <= 0:
                    raise ValueError("Sides must be positive.")
                angle = math.degrees(math.atan2(opposite, adjacent))
                print("Angle =", angle, "degrees")
                print("Other acute angle =", 90 - angle, "degrees")

            elif choice == "8":
                opposite = float(input("Enter opposite side: "))
                adjacent = float(input("Enter adjacent side: "))
                if opposite <= 0 or adjacent <= 0:
                    raise ValueError("Sides must be positive.")
                hypotenuse = math.hypot(opposite, adjacent)
                angle = math.degrees(math.atan2(opposite, adjacent))
                print("Hypotenuse =", hypotenuse)
                print("First angle =", angle, "degrees")
                print("Second angle =", 90 - angle, "degrees")
                print("Right angle = 90 degrees")
                print("Area =", 0.5 * opposite * adjacent)
                print("Perimeter =", opposite + adjacent + hypotenuse)

            elif choice == "9":
                angle = float(input("Enter angle in degrees: "))
                rad = math.radians(angle)
                sin_value = math.sin(rad)
                cos_value = math.cos(rad)
                tan_value = math.tan(rad) if abs(cos_value) > 1e-10 else None
                print("sin² + cos² =", sin_value ** 2 + cos_value ** 2)
                print("Identity sin² + cos² = 1:", math.isclose(
                    sin_value ** 2 + cos_value ** 2, 1, abs_tol=1e-9
                ))
                if tan_value is not None:
                    print("1 + tan² =", 1 + tan_value ** 2)
                    print("sec² =", 1 / cos_value ** 2)
                    print("Identity 1 + tan² = sec²:", math.isclose(
                        1 + tan_value ** 2, 1 / cos_value ** 2,
                        abs_tol=1e-9
                    ))
                else:
                    print("1 + tan² = Undefined at this angle.")

            elif choice == "10":
                print("\nSTANDARD TRIGONOMETRIC VALUES")
                print("Angle   sin       cos       tan")
                for angle in (0, 30, 45, 60, 90):
                    rad = math.radians(angle)
                    s, c = math.sin(rad), math.cos(rad)
                    t = "Undefined" if abs(c) < 1e-10 else round(s / c, 4)
                    print(f"{angle:>3}°   {s:.4f}    {c:.4f}    {t}")

            elif choice == "11":
                print("Calculator closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

completetrigonometrycalculator()