import math

def combinedsolidvolumecalculator():
    print("Combined Solid Volume Calculator")
    print("1. Cylinder + Hemisphere")
    print("2. Cone + Hemisphere")
    print("3. Cylinder + Cone")
    print("4. Cylinder + Hemisphere + Cone")
    print("5. Cube + Sphere")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        radius = float(input("Enter common radius: "))
        height = float(input("Enter cylinder height: "))
        volume = math.pi * radius ** 2 * height + (2 / 3) * math.pi * radius ** 3

    elif choice == "2":
        radius = float(input("Enter common radius: "))
        height = float(input("Enter cone height: "))
        volume = (1 / 3) * math.pi * radius ** 2 * height + (2 / 3) * math.pi * radius ** 3

    elif choice == "3":
        radius = float(input("Enter common radius: "))
        cylinder_height = float(input("Enter cylinder height: "))
        cone_height = float(input("Enter cone height: "))
        volume = math.pi * radius ** 2 * cylinder_height + (1 / 3) * math.pi * radius ** 2 * cone_height

    elif choice == "4":
        radius = float(input("Enter common radius: "))
        cylinder_height = float(input("Enter cylinder height: "))
        cone_height = float(input("Enter cone height: "))
        volume = (math.pi * radius ** 2 * cylinder_height +
                  (2 / 3) * math.pi * radius ** 3 +
                  (1 / 3) * math.pi * radius ** 2 * cone_height)

    elif choice == "5":
        side = float(input("Enter cube side length: "))
        radius = float(input("Enter sphere radius: "))
        volume = side ** 3 + (4 / 3) * math.pi * radius ** 3

    else:
        print("Invalid choice.")
        return

    if choice in ("1", "2", "3", "4") and radius <= 0:
        print("Radius must be positive.")
        return

    if choice == "1" and height <= 0:
        print("Height must be positive.")
        return

    if choice == "2" and height <= 0:
        print("Height must be positive.")
        return

    if choice == "3" and (cylinder_height <= 0 or cone_height <= 0):
        print("Heights must be positive.")
        return

    if choice == "4" and (cylinder_height <= 0 or cone_height <= 0):
        print("Heights must be positive.")
        return

    if choice == "5" and (side <= 0 or radius <= 0):
        print("Dimensions must be positive.")
        return

    print("Combined Solid Volume =", round(volume, 2), "cubic units")

combinedsolidvolumecalculator()