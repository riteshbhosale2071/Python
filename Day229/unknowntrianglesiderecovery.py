def unknowntrianglesiderecovery():
    print("Unknown Triangle Side Recovery :")

    while True:
        print("\n1. Recover third side using two sides and included angle (SAS)")
        print("2. Recover missing side using Pythagorean theorem")
        print("3. Recover corresponding side using triangle proportion")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            import math

            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            angle = float(input("Enter included angle in degrees: "))

            if a <= 0 or b <= 0 or not 0 <= angle <= 180:
                print("Invalid input.")
                continue

            c_squared = a**2 + b**2 - 2 * a * b * math.cos(math.radians(angle))
            c = math.sqrt(max(0, c_squared))

            print("Recovered third side:", round(c, 4))

        elif choice == "2":
            print("\n1. Find hypotenuse")
            print("2. Find missing perpendicular side")

            subchoice = input("Enter your choice: ")

            if subchoice == "1":
                a = float(input("Enter first perpendicular side: "))
                b = float(input("Enter second perpendicular side: "))

                if a <= 0 or b <= 0:
                    print("Side lengths must be positive.")
                else:
                    c = (a**2 + b**2)**0.5
                    print("Recovered hypotenuse:", round(c, 4))

            elif subchoice == "2":
                c = float(input("Enter hypotenuse: "))
                a = float(input("Enter known perpendicular side: "))

                if c <= 0 or a <= 0:
                    print("Side lengths must be positive.")
                elif a >= c:
                    print("Hypotenuse must be greater than the known side.")
                else:
                    b = (c**2 - a**2)**0.5
                    print("Recovered missing side:", round(b, 4))

            else:
                print("Invalid choice.")

        elif choice == "3":
            known_side = float(input("Enter known side of first triangle: "))
            corresponding_side = float(input("Enter corresponding side of second triangle: "))
            target_side = float(input("Enter another side of first triangle: "))

            if known_side <= 0 or corresponding_side <= 0 or target_side <= 0:
                print("All side lengths must be positive.")
            else:
                scale_factor = corresponding_side / known_side
                missing_side = target_side * scale_factor

                print("Scale factor:", round(scale_factor, 4))
                print("Recovered corresponding side:", round(missing_side, 4))

        elif choice == "4":
            print("Exiting Unknown Triangle Side Recovery.")
            break

        else:
            print("Invalid choice. Please try again.")

unknowntrianglesiderecovery()