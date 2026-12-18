import math

def completegeometryvisualization():

    while True:
        print("\nComplete Geometry Visualization Application")
        print("1. Visualize Triangle")
        print("2. Visualize Circle")
        print("3. Visualize Rectangle")
        print("4. Visualize Square")
        print("5. Visualize Cube")
        print("6. Visualize Cuboid")
        print("7. Visualize Cylinder")
        print("8. Visualize Sphere")
        print("9. Visualize Cone")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            base = float(input("Enter triangle base: "))
            height = float(input("Enter triangle height: "))

            if base > 0 and height > 0:
                area = 0.5 * base * height
                print("\nTriangle Visualization")
                print("       /|")
                print("      / |")
                print("     /  |")
                print("    /___|")
                print("Base:", base)
                print("Height:", height)
                print("Area:", round(area, 2))
            else:
                print("Enter positive values.")

        elif choice == "2":
            radius = float(input("Enter circle radius: "))

            if radius > 0:
                print("\nCircle Visualization")
                print("      *****")
                print("   **       **")
                print("  *     |     *")
                print("  *-----+-----*")
                print("  *           *")
                print("   **       **")
                print("      *****")
                print("Radius:", radius)
                print("Area:", round(math.pi * radius ** 2, 2))
                print("Circumference:", round(2 * math.pi * radius, 2))
            else:
                print("Radius must be positive.")

        elif choice == "3":
            length = float(input("Enter rectangle length: "))
            breadth = float(input("Enter rectangle breadth: "))

            if length > 0 and breadth > 0:
                print("\nRectangle Visualization")
                print("+------------------+")
                print("|                  |")
                print("|                  |")
                print("+------------------+")
                print("Length:", length)
                print("Breadth:", breadth)
                print("Area:", round(length * breadth, 2))
                print("Perimeter:", round(2 * (length + breadth), 2))
            else:
                print("Enter positive dimensions.")

        elif choice == "4":
            side = float(input("Enter square side: "))

            if side > 0:
                print("\nSquare Visualization")
                print("+----------+")
                print("|          |")
                print("|          |")
                print("+----------+")
                print("Side:", side)
                print("Area:", round(side ** 2, 2))
                print("Perimeter:", round(4 * side, 2))
                print("Diagonal:", round(side * math.sqrt(2), 2))
            else:
                print("Side must be positive.")

        elif choice == "5":
            side = float(input("Enter cube side: "))

            if side > 0:
                print("\nCube Visualization")
                print("      +-------+")
                print("     /       /|")
                print("    +-------+ |")
                print("    |       | +")
                print("    |       |/")
                print("    +-------+")
                print("Side:", side)
                print("Volume:", round(side ** 3, 2))
                print("Surface Area:", round(6 * side ** 2, 2))
            else:
                print("Side must be positive.")

        elif choice == "6":
            length = float(input("Enter cuboid length: "))
            breadth = float(input("Enter cuboid breadth: "))
            height = float(input("Enter cuboid height: "))

            if length > 0 and breadth > 0 and height > 0:
                volume = length * breadth * height
                surface_area = 2 * (
                    length * breadth + breadth * height + height * length
                )

                print("\nCuboid Visualization")
                print("      +-----------+")
                print("     /           /|")
                print("    +-----------+ |")
                print("    |           | +")
                print("    |           |/")
                print("    +-----------+")
                print("Length:", length)
                print("Breadth:", breadth)
                print("Height:", height)
                print("Volume:", round(volume, 2))
                print("Total Surface Area:", round(surface_area, 2))
            else:
                print("Enter positive dimensions.")

        elif choice == "7":
            radius = float(input("Enter cylinder radius: "))
            height = float(input("Enter cylinder height: "))

            if radius > 0 and height > 0:
                volume = math.pi * radius ** 2 * height
                surface_area = 2 * math.pi * radius * (radius + height)

                print("\nCylinder Visualization")
                print("      _______")
                print("    /         \\")
                print("   |           |")
                print("   |           |")
                print("   |           |")
                print("    \\_________/")
                print("Radius:", radius)
                print("Height:", height)
                print("Volume:", round(volume, 2))
                print("Total Surface Area:", round(surface_area, 2))
            else:
                print("Enter positive dimensions.")

        elif choice == "8":
            radius = float(input("Enter sphere radius: "))

            if radius > 0:
                volume = (4 / 3) * math.pi * radius ** 3
                surface_area = 4 * math.pi * radius ** 2

                print("\nSphere Visualization")
                print("       *****")
                print("    **       **")
                print("   *     |     *")
                print("   *-----+-----*")
                print("   *           *")
                print("    **       **")
                print("       *****")
                print("Radius:", radius)
                print("Volume:", round(volume, 2))
                print("Surface Area:", round(surface_area, 2))
            else:
                print("Radius must be positive.")

        elif choice == "9":
            radius = float(input("Enter cone radius: "))
            height = float(input("Enter cone height: "))

            if radius > 0 and height > 0:
                slant = math.sqrt(radius ** 2 + height ** 2)
                volume = (math.pi * radius ** 2 * height) / 3
                surface_area = math.pi * radius * (radius + slant)

                print("\nCone Visualization")
                print("          /\\")
                print("         /  \\")
                print("        /    \\")
                print("       /      \\")
                print("      /________\\")
                print("Radius:", radius)
                print("Height:", height)
                print("Slant Height:", round(slant, 2))
                print("Volume:", round(volume, 2))
                print("Total Surface Area:", round(surface_area, 2))
            else:
                print("Enter positive dimensions.")

        elif choice == "10":
            print("Exiting Complete Geometry Visualization Application.")
            break

        else:
            print("Invalid choice. Please try again.")

completegeometryvisualization()