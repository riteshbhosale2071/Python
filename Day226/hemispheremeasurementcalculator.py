import math

def hemispheremeasurementcalculator():
    print("Hemisphere Measurement Calculator")
    print("1. Calculate Curved Surface Area")
    print("2. Calculate Total Surface Area")
    print("3. Calculate Volume")
    print("4. Calculate Radius from Volume")
    print("5. Calculate Radius from Surface Area")

    choice = input("Enter your choice (1-5): ")

    if choice in ("1", "2", "3"):
        radius = float(input("Enter hemisphere radius: "))

        if radius <= 0:
            print("Radius must be positive.")
            return

        if choice == "1":
            result = 2 * math.pi * radius ** 2
            label = "Curved Surface Area"
            unit = "square units"
        elif choice == "2":
            result = 3 * math.pi * radius ** 2
            label = "Total Surface Area"
            unit = "square units"
        else:
            result = (2 / 3) * math.pi * radius ** 3
            label = "Volume"
            unit = "cubic units"

        print(label, "=", round(result, 2), unit)

    elif choice == "4":
        volume = float(input("Enter hemisphere volume: "))

        if volume <= 0:
            print("Volume must be positive.")
            return

        radius = ((3 * volume) / (2 * math.pi)) ** (1 / 3)
        print("Radius =", round(radius, 2), "units")

    elif choice == "5":
        area = float(input("Enter curved surface area: "))

        if area <= 0:
            print("Area must be positive.")
            return

        radius = math.sqrt(area / (2 * math.pi))
        print("Radius =", round(radius, 2), "units")

    else:
        print("Invalid choice.")

hemispheremeasurementcalculator()