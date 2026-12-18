import math

def solidreshapingsimulation():

    while True:
        print("\nSolid Reshaping Simulation")
        print("1. Sphere to Cube")
        print("2. Cube to Sphere")
        print("3. Cylinder to Cube")
        print("4. Cube to Cylinder")
        print("5. Cylinder to Sphere")
        print("6. Sphere to Cylinder")
        print("7. Compare Original and New Volumes")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter sphere radius: "))

            if radius > 0:
                volume = (4 / 3) * math.pi * radius ** 3
                side = volume ** (1 / 3)
                print("Volume of Sphere:", round(volume, 2))
                print("Side of Equivalent Cube:", round(side, 2))
            else:
                print("Radius must be positive.")

        elif choice == "2":
            side = float(input("Enter cube side: "))

            if side > 0:
                volume = side ** 3
                radius = ((3 * volume) / (4 * math.pi)) ** (1 / 3)
                print("Volume of Cube:", round(volume, 2))
                print("Radius of Equivalent Sphere:", round(radius, 2))
            else:
                print("Side must be positive.")

        elif choice == "3":
            radius = float(input("Enter cylinder radius: "))
            height = float(input("Enter cylinder height: "))

            if radius > 0 and height > 0:
                volume = math.pi * radius ** 2 * height
                side = volume ** (1 / 3)
                print("Volume of Cylinder:", round(volume, 2))
                print("Side of Equivalent Cube:", round(side, 2))
            else:
                print("Radius and height must be positive.")

        elif choice == "4":
            side = float(input("Enter cube side: "))
            radius = float(input("Enter cylinder radius: "))

            if side > 0 and radius > 0:
                volume = side ** 3
                height = volume / (math.pi * radius ** 2)
                print("Volume of Cube:", round(volume, 2))
                print("Height of Equivalent Cylinder:", round(height, 2))
            else:
                print("Side and radius must be positive.")

        elif choice == "5":
            radius = float(input("Enter cylinder radius: "))
            height = float(input("Enter cylinder height: "))

            if radius > 0 and height > 0:
                volume = math.pi * radius ** 2 * height
                sphere_radius = ((3 * volume) / (4 * math.pi)) ** (1 / 3)
                print("Volume of Cylinder:", round(volume, 2))
                print("Radius of Equivalent Sphere:", round(sphere_radius, 2))
            else:
                print("Radius and height must be positive.")

        elif choice == "6":
            radius = float(input("Enter sphere radius: "))
            cylinder_radius = float(input("Enter cylinder radius: "))

            if radius > 0 and cylinder_radius > 0:
                volume = (4 / 3) * math.pi * radius ** 3
                height = volume / (math.pi * cylinder_radius ** 2)
                print("Volume of Sphere:", round(volume, 2))
                print("Height of Equivalent Cylinder:", round(height, 2))
            else:
                print("Both radii must be positive.")

        elif choice == "7":
            original = float(input("Enter original solid volume: "))
            reshaped = float(input("Enter new solid volume: "))

            if original > 0 and reshaped > 0:
                difference = abs(original - reshaped)
                print("Original Volume:", round(original, 2))
                print("New Volume:", round(reshaped, 2))
                print("Volume Difference:", round(difference, 2))

                if math.isclose(original, reshaped, rel_tol=1e-6):
                    print("Result: Volume is conserved.")
                else:
                    print("Result: Volume is not conserved.")
            else:
                print("Volumes must be positive.")

        elif choice == "8":
            print("Exiting Solid Reshaping Simulation.")
            break

        else:
            print("Invalid choice. Please try again.")

solidreshapingsimulation()