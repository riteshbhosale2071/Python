import math

def soliddimensionrecovery():

    while True:
        print("\nSolid Dimension Recovery System:")
        print("1. Find Cuboid Length")
        print("2. Find Cuboid Width")
        print("3. Find Cuboid Height")
        print("4. Find Cube Side")
        print("5. Find Cylinder Radius")
        print("6. Find Cylinder Height")
        print("7. Find Cone Radius")
        print("8. Find Sphere Radius")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            volume = float(input("Enter cuboid volume: "))
            width = float(input("Enter cuboid width: "))
            height = float(input("Enter cuboid height: "))

            if volume <= 0 or width <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                length = volume / (width * height)
                print("Cuboid Length:", round(length, 4))

        elif choice == "2":
            volume = float(input("Enter cuboid volume: "))
            length = float(input("Enter cuboid length: "))
            height = float(input("Enter cuboid height: "))

            if volume <= 0 or length <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                width = volume / (length * height)
                print("Cuboid Width:", round(width, 4))

        elif choice == "3":
            volume = float(input("Enter cuboid volume: "))
            length = float(input("Enter cuboid length: "))
            width = float(input("Enter cuboid width: "))

            if volume <= 0 or length <= 0 or width <= 0:
                print("Enter positive values.")
            else:
                height = volume / (length * width)
                print("Cuboid Height:", round(height, 4))

        elif choice == "4":
            volume = float(input("Enter cube volume: "))

            if volume <= 0:
                print("Enter a positive volume.")
            else:
                side = volume ** (1 / 3)
                print("Cube Side Length:", round(side, 4))

        elif choice == "5":
            volume = float(input("Enter cylinder volume: "))
            height = float(input("Enter cylinder height: "))

            if volume <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                radius = math.sqrt(volume / (math.pi * height))
                print("Cylinder Radius:", round(radius, 4))

        elif choice == "6":
            volume = float(input("Enter cylinder volume: "))
            radius = float(input("Enter cylinder radius: "))

            if volume <= 0 or radius <= 0:
                print("Enter positive values.")
            else:
                height = volume / (math.pi * radius ** 2)
                print("Cylinder Height:", round(height, 4))

        elif choice == "7":
            volume = float(input("Enter cone volume: "))
            height = float(input("Enter cone height: "))

            if volume <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                radius = math.sqrt((3 * volume) / (math.pi * height))
                print("Cone Radius:", round(radius, 4))

        elif choice == "8":
            volume = float(input("Enter sphere volume: "))

            if volume <= 0:
                print("Enter a positive volume.")
            else:
                radius = ((3 * volume) / (4 * math.pi)) ** (1 / 3)
                print("Sphere Radius:", round(radius, 4))

        elif choice == "9":
            print("Exiting Solid Dimension Recovery System.")
            break

        else:
            print("Invalid choice. Please try again.")

soliddimensionrecovery()