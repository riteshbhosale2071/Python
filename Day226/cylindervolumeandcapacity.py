import math

def cylindervolumeandcapacity():
    print("Cylinder Volume and Capacity Calculator")
    print("1. Calculate Volume")
    print("2. Calculate Capacity in Litres")
    print("3. Calculate Radius")
    print("4. Calculate Height")

    choice = input("Enter your choice (1-4): ")

    if choice in ("1", "2"):
        radius = float(input("Enter cylinder radius: "))
        height = float(input("Enter cylinder height: "))

        if radius <= 0 or height <= 0:
            print("Radius and height must be positive.")
            return

        volume = math.pi * radius ** 2 * height

        if choice == "1":
            print("Cylinder Volume =", round(volume, 2), "cubic units")
        else:
            print("Cylinder Capacity =", round(volume / 1000, 2), "litres")
            print("Note: Dimensions must be entered in centimetres.")

    elif choice == "3":
        volume = float(input("Enter cylinder volume: "))
        height = float(input("Enter cylinder height: "))

        if volume <= 0 or height <= 0:
            print("Volume and height must be positive.")
            return

        radius = math.sqrt(volume / (math.pi * height))
        print("Cylinder Radius =", round(radius, 2), "units")

    elif choice == "4":
        volume = float(input("Enter cylinder volume: "))
        radius = float(input("Enter cylinder radius: "))

        if volume <= 0 or radius <= 0:
            print("Volume and radius must be positive.")
            return

        height = volume / (math.pi * radius ** 2)
        print("Cylinder Height =", round(height, 2), "units")

    else:
        print("Invalid choice.")

cylindervolumeandcapacity()