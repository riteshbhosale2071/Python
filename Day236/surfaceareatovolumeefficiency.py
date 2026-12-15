import math

def surfaceareatovolumeefficiency():

    while True:
        print("\nSurface Area to Volume Efficiency Analyzer")
        print("1. Calculate Cube Surface Area to Volume Ratio")
        print("2. Calculate Sphere Surface Area to Volume Ratio")
        print("3. Calculate Cylinder Surface Area to Volume Ratio")
        print("4. Calculate Cuboid Surface Area to Volume Ratio")
        print("5. Compare Two Solids")
        print("6. Calculate Volume from Surface Area and Ratio")
        print("7. Calculate Surface Area from Volume and Ratio")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            side = float(input("Enter cube side: "))

            if side > 0:
                area = 6 * side ** 2
                volume = side ** 3
                ratio = area / volume

                print("Surface Area =", area)
                print("Volume =", volume)
                print("SA to Volume Ratio =", ratio)
            else:
                print("Side must be positive.")

        elif choice == "2":
            radius = float(input("Enter sphere radius: "))

            if radius > 0:
                area = 4 * math.pi * radius ** 2
                volume = (4 / 3) * math.pi * radius ** 3
                ratio = area / volume

                print("Surface Area =", area)
                print("Volume =", volume)
                print("SA to Volume Ratio =", ratio)
            else:
                print("Radius must be positive.")

        elif choice == "3":
            radius = float(input("Enter cylinder radius: "))
            height = float(input("Enter cylinder height: "))

            if radius > 0 and height > 0:
                area = 2 * math.pi * radius * (radius + height)
                volume = math.pi * radius ** 2 * height
                ratio = area / volume

                print("Total Surface Area =", area)
                print("Volume =", volume)
                print("SA to Volume Ratio =", ratio)
            else:
                print("Radius and height must be positive.")

        elif choice == "4":
            length = float(input("Enter cuboid length: "))
            width = float(input("Enter cuboid width: "))
            height = float(input("Enter cuboid height: "))

            if length > 0 and width > 0 and height > 0:
                area = 2 * (length * width + width * height + height * length)
                volume = length * width * height
                ratio = area / volume

                print("Surface Area =", area)
                print("Volume =", volume)
                print("SA to Volume Ratio =", ratio)
            else:
                print("Dimensions must be positive.")

        elif choice == "5":
            area1 = float(input("Enter first solid surface area: "))
            volume1 = float(input("Enter first solid volume: "))
            area2 = float(input("Enter second solid surface area: "))
            volume2 = float(input("Enter second solid volume: "))

            if area1 > 0 and volume1 > 0 and area2 > 0 and volume2 > 0:
                ratio1 = area1 / volume1
                ratio2 = area2 / volume2

                print("First Solid Ratio =", ratio1)
                print("Second Solid Ratio =", ratio2)

                if ratio1 > ratio2:
                    print("First solid has higher surface area efficiency.")
                elif ratio2 > ratio1:
                    print("Second solid has higher surface area efficiency.")
                else:
                    print("Both solids have equal ratios.")
            else:
                print("All values must be positive.")

        elif choice == "6":
            area = float(input("Enter surface area: "))
            ratio = float(input("Enter surface area to volume ratio: "))

            if area > 0 and ratio > 0:
                volume = area / ratio
                print("Volume =", volume)
            else:
                print("Values must be positive.")

        elif choice == "7":
            volume = float(input("Enter volume: "))
            ratio = float(input("Enter surface area to volume ratio: "))

            if volume > 0 and ratio > 0:
                area = volume * ratio
                print("Surface Area =", area)
            else:
                print("Values must be positive.")

        elif choice == "8":
            print("Exiting Surface Area to Volume Efficiency Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

surfaceareatovolumeefficiency()