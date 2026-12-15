def meltingsolidvolume():
    while True:
        print("\nMelting Solid Volume Simulator")
        print("1. Calculate Final Volume after Melting")
        print("2. Calculate Number of Smaller Solids Formed")
        print("3. Calculate Volume of Each New Solid")
        print("4. Calculate Final Radius of Sphere")
        print("5. Calculate Final Side of Cube")
        print("6. Calculate Final Height of Cylinder")
        print("7. Compare Initial and Final Volume")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            volume = float(input("Enter initial volume: "))
            if volume > 0:
                print("Final Volume =", volume)
            else:
                print("Volume must be positive.")

        elif choice == "2":
            initial = float(input("Enter initial volume: "))
            each = float(input("Enter volume of each new solid: "))

            if initial > 0 and each > 0:
                if initial % each == 0:
                    print("Number of Solids =", int(initial / each))
                else:
                    print("Number of complete solids =", int(initial // each))
                    print("Remaining Volume =", initial % each)
            else:
                print("Volumes must be positive.")

        elif choice == "3":
            initial = float(input("Enter initial volume: "))
            number = int(input("Enter number of new solids: "))

            if initial > 0 and number > 0:
                print("Volume of Each Solid =", initial / number)
            else:
                print("Enter valid positive values.")

        elif choice == "4":
            import math

            volume = float(input("Enter total volume of melted material: "))
            if volume > 0:
                radius = ((3 * volume) / (4 * math.pi)) ** (1 / 3)
                print("Final Sphere Radius =", radius)
            else:
                print("Volume must be positive.")

        elif choice == "5":
            volume = float(input("Enter total volume of melted material: "))
            if volume > 0:
                side = volume ** (1 / 3)
                print("Final Cube Side =", side)
            else:
                print("Volume must be positive.")

        elif choice == "6":
            import math

            volume = float(input("Enter total volume of melted material: "))
            radius = float(input("Enter cylinder radius: "))

            if volume > 0 and radius > 0:
                height = volume / (math.pi * radius ** 2)
                print("Final Cylinder Height =", height)
            else:
                print("Volume and radius must be positive.")

        elif choice == "7":
            initial = float(input("Enter initial volume: "))
            final = float(input("Enter final volume: "))

            if initial > 0 and final > 0:
                print("Initial Volume =", initial)
                print("Final Volume =", final)

                if abs(initial - final) < 0.000001:
                    print("Volume is conserved.")
                else:
                    print("Volume difference =", abs(initial - final))
                    print("Volume is not conserved.")
            else:
                print("Volumes must be positive.")

        elif choice == "8":
            print("Exiting Melting Solid Volume Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

meltingsolidvolume()