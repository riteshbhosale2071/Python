import math

def watertankcapacitycalculator():
    print("Water Tank Capacity Calculator")
    print("1. Rectangular Tank")
    print("2. Cylindrical Tank")
    print("3. Cubical Tank")

    choice = input("Enter tank type (1-3): ")

    if choice == "1":
        length = float(input("Enter tank length in metres: "))
        breadth = float(input("Enter tank breadth in metres: "))
        height = float(input("Enter tank height in metres: "))

        if length <= 0 or breadth <= 0 or height <= 0:
            print("All dimensions must be positive.")
            return

        volume = length * breadth * height

    elif choice == "2":
        radius = float(input("Enter tank radius in metres: "))
        height = float(input("Enter tank height in metres: "))

        if radius <= 0 or height <= 0:
            print("Radius and height must be positive.")
            return

        volume = math.pi * radius ** 2 * height

    elif choice == "3":
        side = float(input("Enter tank side length in metres: "))

        if side <= 0:
            print("Side length must be positive.")
            return

        volume = side ** 3

    else:
        print("Invalid choice.")
        return

    capacity = volume * 1000

    print("Tank Volume =", round(volume, 3), "cubic metres")
    print("Water Tank Capacity =", round(capacity, 2), "litres")
    print("Capacity =", round(capacity / 1000, 3), "kilolitres")

watertankcapacitycalculator()