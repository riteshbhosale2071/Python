import math

def mixedsolidsurfaceareaandvolume():
    print("Mixed Solid Surface Area and Volume Analyzer")
    print("1. Cube")
    print("2. Cuboid")
    print("3. Cylinder")
    print("4. Cone")
    print("5. Sphere")
    print("6. Hemisphere")

    choice = input("Select solid type (1-6): ")

    if choice == "1":
        side = float(input("Enter cube side: "))
        if side <= 0:
            print("Side must be positive.")
            return
        area = 6 * side ** 2
        volume = side ** 3

    elif choice == "2":
        length = float(input("Enter cuboid length: "))
        breadth = float(input("Enter cuboid breadth: "))
        height = float(input("Enter cuboid height: "))
        if min(length, breadth, height) <= 0:
            print("All dimensions must be positive.")
            return
        area = 2 * (length * breadth + breadth * height + height * length)
        volume = length * breadth * height

    elif choice == "3":
        radius = float(input("Enter cylinder radius: "))
        height = float(input("Enter cylinder height: "))
        if radius <= 0 or height <= 0:
            print("Dimensions must be positive.")
            return
        area = 2 * math.pi * radius * (radius + height)
        volume = math.pi * radius ** 2 * height

    elif choice == "4":
        radius = float(input("Enter cone radius: "))
        height = float(input("Enter cone height: "))
        if radius <= 0 or height <= 0:
            print("Dimensions must be positive.")
            return
        slant = math.sqrt(radius ** 2 + height ** 2)
        area = math.pi * radius * (radius + slant)
        volume = math.pi * radius ** 2 * height / 3

    elif choice == "5":
        radius = float(input("Enter sphere radius: "))
        if radius <= 0:
            print("Radius must be positive.")
            return
        area = 4 * math.pi * radius ** 2
        volume = (4 / 3) * math.pi * radius ** 3

    elif choice == "6":
        radius = float(input("Enter hemisphere radius: "))
        if radius <= 0:
            print("Radius must be positive.")
            return
        area = 3 * math.pi * radius ** 2
        volume = (2 / 3) * math.pi * radius ** 3

    else:
        print("Invalid choice.")
        return

    print("Total Surface Area =", round(area, 2), "square units")
    print("Volume =", round(volume, 2), "cubic units")

mixedsolidsurfaceareaandvolume()