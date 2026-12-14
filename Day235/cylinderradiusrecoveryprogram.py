import math

def cylinderradiusrecoveryprogram():

    while True:
        print("\nCylinder Radius Recovery Program:")
        print("1. Find Radius Using Volume and Height")
        print("2. Find Radius Using Curved Surface Area and Height")
        print("3. Find Radius Using Total Surface Area and Height")
        print("4. Find Radius Using Base Area")
        print("5. Find Radius Using Volume and Curved Surface Area")
        print("6. Calculate Cylinder Diameter")
        print("7. Calculate Cylinder Base Area")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            volume = float(input("Enter cylinder volume: "))
            height = float(input("Enter cylinder height: "))

            if volume <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                radius = math.sqrt(volume / (math.pi * height))
                print("Cylinder Radius:", round(radius, 4))

        elif choice == "2":
            curved_area = float(input("Enter curved surface area: "))
            height = float(input("Enter cylinder height: "))

            if curved_area <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                radius = curved_area / (2 * math.pi * height)
                print("Cylinder Radius:", round(radius, 4))

        elif choice == "3":
            total_area = float(input("Enter total surface area: "))
            height = float(input("Enter cylinder height: "))

            if total_area <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                discriminant = height ** 2 - 4 * (
                    height ** 2 - total_area / math.pi
                )

                if discriminant < 0:
                    print("No real radius exists for these values.")
                else:
                    radius = (height + math.sqrt(discriminant)) / 2
                    print("Cylinder Radius:", round(radius, 4))

        elif choice == "4":
            base_area = float(input("Enter base area of cylinder: "))

            if base_area <= 0:
                print("Enter a positive base area.")
            else:
                radius = math.sqrt(base_area / math.pi)
                print("Cylinder Radius:", round(radius, 4))

        elif choice == "5":
            volume = float(input("Enter cylinder volume: "))
            curved_area = float(input("Enter curved surface area: "))

            if volume <= 0 or curved_area <= 0:
                print("Enter positive values.")
            else:
                radius = (2 * volume) / curved_area
                print("Cylinder Radius:", round(radius, 4))

        elif choice == "6":
            volume = float(input("Enter cylinder volume: "))
            height = float(input("Enter cylinder height: "))

            if volume <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                radius = math.sqrt(volume / (math.pi * height))
                diameter = 2 * radius

                print("Cylinder Radius:", round(radius, 4))
                print("Cylinder Diameter:", round(diameter, 4))

        elif choice == "7":
            radius = float(input("Enter cylinder radius: "))

            if radius <= 0:
                print("Enter a positive radius.")
            else:
                base_area = math.pi * radius ** 2
                print("Cylinder Base Area:", round(base_area, 4))

        elif choice == "8":
            print("Exiting Cylinder Radius Recovery Program.")
            break

        else:
            print("Invalid choice. Please try again.")

cylinderradiusrecoveryprogram()