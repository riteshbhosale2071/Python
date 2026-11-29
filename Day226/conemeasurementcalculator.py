import math

def conemeasurementcalculator():
    print("Cone Measurement Calculator")
    print("1. Calculate Volume")
    print("2. Calculate Curved Surface Area")
    print("3. Calculate Total Surface Area")
    print("4. Calculate Slant Height")
    print("5. Calculate Radius")
    print("6. Calculate Vertical Height")

    choice = input("Enter your choice (1-6): ")

    if choice in ("1", "2", "3"):
        radius = float(input("Enter cone radius: "))
        height = float(input("Enter vertical height: "))

        if radius <= 0 or height <= 0:
            print("Radius and height must be positive.")
            return

        slant = math.sqrt(radius ** 2 + height ** 2)

        if choice == "1":
            result = (math.pi * radius ** 2 * height) / 3
            label = "Volume"
            unit = "cubic units"
        elif choice == "2":
            result = math.pi * radius * slant
            label = "Curved Surface Area"
            unit = "square units"
        else:
            result = math.pi * radius * (radius + slant)
            label = "Total Surface Area"
            unit = "square units"

        print(label, "=", round(result, 2), unit)

    elif choice == "4":
        radius = float(input("Enter cone radius: "))
        height = float(input("Enter vertical height: "))

        if radius <= 0 or height <= 0:
            print("Radius and height must be positive.")
            return

        slant = math.sqrt(radius ** 2 + height ** 2)
        print("Slant Height =", round(slant, 2), "units")

    elif choice == "5":
        volume = float(input("Enter cone volume: "))
        height = float(input("Enter vertical height: "))

        if volume <= 0 or height <= 0:
            print("Volume and height must be positive.")
            return

        radius = math.sqrt((3 * volume) / (math.pi * height))
        print("Radius =", round(radius, 2), "units")

    elif choice == "6":
        volume = float(input("Enter cone volume: "))
        radius = float(input("Enter cone radius: "))

        if volume <= 0 or radius <= 0:
            print("Volume and radius must be positive.")
            return

        height = (3 * volume) / (math.pi * radius ** 2)
        print("Vertical Height =", round(height, 2), "units")

    else:
        print("Invalid choice.")

conemeasurementcalculator()