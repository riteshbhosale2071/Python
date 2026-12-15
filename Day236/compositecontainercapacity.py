import math

def compositecontainercapacity():

    while True:
        print("\nComposite Container Capacity Analyzer")
        print("1. Cylinder with Hemispherical Ends")
        print("2. Cylinder with Conical Top")
        print("3. Cylinder with Hemispherical Bottom")
        print("4. Combined Two Cylinders")
        print("5. Cylinder with Conical Bottom")
        print("6. Calculate Capacity in Liters")
        print("7. Calculate Total Capacity of Multiple Containers")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter radius: "))
            length = float(input("Enter cylindrical length: "))

            if radius > 0 and length >= 0:
                cylinder = math.pi * radius ** 2 * length
                hemispheres = (4 / 3) * math.pi * radius ** 3
                total = cylinder + hemispheres

                print("Cylinder Volume =", cylinder)
                print("Two Hemisphere Volume =", hemispheres)
                print("Total Capacity =", total, "cubic units")
            else:
                print("Enter valid dimensions.")

        elif choice == "2":
            radius = float(input("Enter radius: "))
            height = float(input("Enter cylinder height: "))
            cone_height = float(input("Enter cone height: "))

            if radius > 0 and height >= 0 and cone_height >= 0:
                cylinder = math.pi * radius ** 2 * height
                cone = (1 / 3) * math.pi * radius ** 2 * cone_height
                total = cylinder + cone

                print("Cylinder Volume =", cylinder)
                print("Cone Volume =", cone)
                print("Total Capacity =", total, "cubic units")
            else:
                print("Enter valid dimensions.")

        elif choice == "3":
            radius = float(input("Enter radius: "))
            height = float(input("Enter cylinder height: "))

            if radius > 0 and height >= 0:
                cylinder = math.pi * radius ** 2 * height
                hemisphere = (2 / 3) * math.pi * radius ** 3
                total = cylinder + hemisphere

                print("Cylinder Volume =", cylinder)
                print("Hemisphere Volume =", hemisphere)
                print("Total Capacity =", total, "cubic units")
            else:
                print("Enter valid dimensions.")

        elif choice == "4":
            radius1 = float(input("Enter first cylinder radius: "))
            height1 = float(input("Enter first cylinder height: "))
            radius2 = float(input("Enter second cylinder radius: "))
            height2 = float(input("Enter second cylinder height: "))

            if radius1 > 0 and radius2 > 0 and height1 >= 0 and height2 >= 0:
                volume1 = math.pi * radius1 ** 2 * height1
                volume2 = math.pi * radius2 ** 2 * height2
                total = volume1 + volume2

                print("First Cylinder Volume =", volume1)
                print("Second Cylinder Volume =", volume2)
                print("Total Capacity =", total, "cubic units")
            else:
                print("Enter valid dimensions.")

        elif choice == "5":
            radius = float(input("Enter radius: "))
            cylinder_height = float(input("Enter cylinder height: "))
            cone_height = float(input("Enter cone height: "))

            if radius > 0 and cylinder_height >= 0 and cone_height >= 0:
                cylinder = math.pi * radius ** 2 * cylinder_height
                cone = (1 / 3) * math.pi * radius ** 2 * cone_height
                total = cylinder + cone

                print("Cylinder Volume =", cylinder)
                print("Cone Volume =", cone)
                print("Total Capacity =", total, "cubic units")
            else:
                print("Enter valid dimensions.")

        elif choice == "6":
            volume = float(input("Enter volume in cubic units: "))
            conversion = float(input("Enter conversion factor to liters: "))

            if volume >= 0 and conversion > 0:
                capacity = volume * conversion
                print("Capacity =", capacity, "liters")
            else:
                print("Enter valid values.")

        elif choice == "7":
            number = int(input("Enter number of containers: "))

            if number > 0:
                total = 0

                for i in range(number):
                    volume = float(input("Enter capacity of container " + str(i + 1) + ": "))

                    if volume < 0:
                        print("Capacity cannot be negative.")
                        total = -1
                        break

                    total += volume

                if total >= 0:
                    print("Combined Container Capacity =", total, "cubic units")
            else:
                print("Number of containers must be positive.")

        elif choice == "8":
            print("Exiting Composite Container Capacity Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

compositecontainercapacity()