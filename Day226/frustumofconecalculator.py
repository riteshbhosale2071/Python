import math

def frustumofconecalculator():
    print("Frustum of Cone Calculator")
    print("1. Calculate Volume")
    print("2. Calculate Curved Surface Area")
    print("3. Calculate Total Surface Area")
    print("4. Calculate Slant Height")

    choice = input("Enter your choice (1-4): ")

    if choice in ("1", "2", "3", "4"):
        radius1 = float(input("Enter larger radius: "))
        radius2 = float(input("Enter smaller radius: "))

        if radius1 <= 0 or radius2 <= 0 or radius1 <= radius2:
            print("Larger radius must be greater than smaller radius.")
            return

        if choice == "1":
            height = float(input("Enter vertical height: "))
            if height <= 0:
                print("Height must be positive.")
                return
            volume = (math.pi * height / 3) * (
                radius1 ** 2 + radius2 ** 2 + radius1 * radius2
            )
            print("Volume =", round(volume, 2), "cubic units")

        else:
            slant = math.sqrt(
                height ** 2 + (radius1 - radius2) ** 2
            ) if choice == "4" else 0

            if choice in ("2", "3"):
                height = float(input("Enter vertical height: "))
                if height <= 0:
                    print("Height must be positive.")
                    return
                slant = math.sqrt(height ** 2 + (radius1 - radius2) ** 2)

            if choice == "2":
                area = math.pi * (radius1 + radius2) * slant
                print("Curved Surface Area =", round(area, 2), "square units")

            elif choice == "3":
                area = math.pi * (radius1 + radius2) * slant
                area += math.pi * (radius1 ** 2 + radius2 ** 2)
                print("Total Surface Area =", round(area, 2), "square units")

            elif choice == "4":
                height = float(input("Enter vertical height: "))
                if height <= 0:
                    print("Height must be positive.")
                    return
                slant = math.sqrt(height ** 2 + (radius1 - radius2) ** 2)
                print("Slant Height =", round(slant, 2), "units")

    else:
        print("Invalid choice.")

frustumofconecalculator()