import math

def coneslantheightrecovery():

    while True:
        print("\nCone Slant Height Recovery:")
        print("1. Find Slant Height Using Radius and Vertical Height")
        print("2. Find Slant Height Using Curved Surface Area and Radius")
        print("3. Find Slant Height Using Total Surface Area and Radius")
        print("4. Find Slant Height Using Volume and Radius")
        print("5. Find Vertical Height Using Slant Height and Radius")
        print("6. Find Cone Radius Using Slant Height and Vertical Height")
        print("7. Calculate Cone Curved Surface Area")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter cone radius: "))
            height = float(input("Enter vertical height: "))

            if radius <= 0 or height <= 0:
                print("Enter positive values.")
            else:
                slant = math.sqrt(radius ** 2 + height ** 2)
                print("Cone Slant Height:", round(slant, 4))

        elif choice == "2":
            area = float(input("Enter curved surface area: "))
            radius = float(input("Enter cone radius: "))

            if area <= 0 or radius <= 0:
                print("Enter positive values.")
            else:
                slant = area / (math.pi * radius)
                print("Cone Slant Height:", round(slant, 4))

        elif choice == "3":
            area = float(input("Enter total surface area: "))
            radius = float(input("Enter cone radius: "))

            if area <= 0 or radius <= 0:
                print("Enter positive values.")
            else:
                slant = (area - math.pi * radius ** 2) / (math.pi * radius)

                if slant <= 0:
                    print("Invalid measurements.")
                else:
                    print("Cone Slant Height:", round(slant, 4))

        elif choice == "4":
            volume = float(input("Enter cone volume: "))
            radius = float(input("Enter cone radius: "))

            if volume <= 0 or radius <= 0:
                print("Enter positive values.")
            else:
                height = (3 * volume) / (math.pi * radius ** 2)
                slant = math.sqrt(radius ** 2 + height ** 2)

                print("Vertical Height:", round(height, 4))
                print("Cone Slant Height:", round(slant, 4))

        elif choice == "5":
            slant = float(input("Enter cone slant height: "))
            radius = float(input("Enter cone radius: "))

            if slant <= 0 or radius <= 0:
                print("Enter positive values.")
            elif radius >= slant:
                print("Slant height must be greater than radius.")
            else:
                height = math.sqrt(slant ** 2 - radius ** 2)
                print("Vertical Height:", round(height, 4))

        elif choice == "6":
            slant = float(input("Enter cone slant height: "))
            height = float(input("Enter vertical height: "))

            if slant <= 0 or height < 0:
                print("Enter valid measurements.")
            elif height >= slant:
                print("Slant height must be greater than vertical height.")
            else:
                radius = math.sqrt(slant ** 2 - height ** 2)
                print("Cone Radius:", round(radius, 4))

        elif choice == "7":
            radius = float(input("Enter cone radius: "))
            slant = float(input("Enter cone slant height: "))

            if radius <= 0 or slant <= 0 or slant < radius:
                print("Enter valid cone measurements.")
            else:
                area = math.pi * radius * slant
                print("Curved Surface Area:", round(area, 4))

        elif choice == "8":
            print("Exiting Cone Slant Height Recovery.")
            break

        else:
            print("Invalid choice. Please try again.")

coneslantheightrecovery()