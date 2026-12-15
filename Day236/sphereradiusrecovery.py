import math

def sphereradiusrecovery():

    while True:
        print("\nSphere Radius Recovery System")
        print("1. Calculate Radius from Diameter")
        print("2. Calculate Radius from Surface Area")
        print("3. Calculate Radius from Volume")
        print("4. Calculate Radius from Curved Surface Area")
        print("5. Calculate Diameter from Radius")
        print("6. Calculate Surface Area from Radius")
        print("7. Calculate Volume from Radius")
        print("8. Calculate Radius from Circumference")
        print("9. Verify Sphere Surface Area")
        print("10. Verify Sphere Volume")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            diameter = float(input("Enter diameter: "))
            if diameter > 0:
                print("Radius =", diameter / 2)
            else:
                print("Diameter must be positive.")

        elif choice == "2":
            area = float(input("Enter surface area: "))
            if area > 0:
                radius = math.sqrt(area / (4 * math.pi))
                print("Radius =", radius)
            else:
                print("Surface area must be positive.")

        elif choice == "3":
            volume = float(input("Enter volume: "))
            if volume > 0:
                radius = ((3 * volume) / (4 * math.pi)) ** (1 / 3)
                print("Radius =", radius)
            else:
                print("Volume must be positive.")

        elif choice == "4":
            area = float(input("Enter curved surface area: "))
            if area > 0:
                radius = math.sqrt(area / (4 * math.pi))
                print("Radius =", radius)
            else:
                print("Curved surface area must be positive.")

        elif choice == "5":
            radius = float(input("Enter radius: "))
            if radius > 0:
                print("Diameter =", 2 * radius)
            else:
                print("Radius must be positive.")

        elif choice == "6":
            radius = float(input("Enter radius: "))
            if radius > 0:
                area = 4 * math.pi * radius ** 2
                print("Surface Area =", area)
            else:
                print("Radius must be positive.")

        elif choice == "7":
            radius = float(input("Enter radius: "))
            if radius > 0:
                volume = (4 / 3) * math.pi * radius ** 3
                print("Volume =", volume)
            else:
                print("Radius must be positive.")

        elif choice == "8":
            circumference = float(input("Enter great circle circumference: "))
            if circumference > 0:
                radius = circumference / (2 * math.pi)
                print("Radius =", radius)
            else:
                print("Circumference must be positive.")

        elif choice == "9":
            radius = float(input("Enter radius: "))
            area = float(input("Enter given surface area: "))
            if radius > 0 and area > 0:
                calculated = 4 * math.pi * radius ** 2
                print("Calculated Surface Area =", calculated)
                if math.isclose(calculated, area, rel_tol=1e-6):
                    print("Surface area is correct.")
                else:
                    print("Surface area is incorrect.")
            else:
                print("Values must be positive.")

        elif choice == "10":
            radius = float(input("Enter radius: "))
            volume = float(input("Enter given volume: "))
            if radius > 0 and volume > 0:
                calculated = (4 / 3) * math.pi * radius ** 3
                print("Calculated Volume =", calculated)
                if math.isclose(calculated, volume, rel_tol=1e-6):
                    print("Volume is correct.")
                else:
                    print("Volume is incorrect.")
            else:
                print("Values must be positive.")

        elif choice == "11":
            print("Exiting Sphere Radius Recovery System.")
            break

        else:
            print("Invalid choice. Please try again.")

sphereradiusrecovery()