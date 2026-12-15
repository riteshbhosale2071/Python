def solidvolumeconversion():
    while True:
        print("\nSolid Volume Conversion System")
        print("1. Cubic Meter to Cubic Centimeter")
        print("2. Cubic Centimeter to Cubic Meter")
        print("3. Cubic Meter to Liter")
        print("4. Liter to Cubic Meter")
        print("5. Cubic Centimeter to Milliliter")
        print("6. Milliliter to Cubic Centimeter")
        print("7. Cubic Foot to Cubic Meter")
        print("8. Cubic Meter to Cubic Foot")
        print("9. Cubic Inch to Cubic Centimeter")
        print("10. Cubic Centimeter to Cubic Inch")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            value = float(input("Enter volume in cubic meters: "))
            if value >= 0:
                print("Volume in cubic centimeters =", value * 1000000)
            else:
                print("Volume cannot be negative.")

        elif choice == "2":
            value = float(input("Enter volume in cubic centimeters: "))
            if value >= 0:
                print("Volume in cubic meters =", value / 1000000)
            else:
                print("Volume cannot be negative.")

        elif choice == "3":
            value = float(input("Enter volume in cubic meters: "))
            if value >= 0:
                print("Volume in liters =", value * 1000)
            else:
                print("Volume cannot be negative.")

        elif choice == "4":
            value = float(input("Enter volume in liters: "))
            if value >= 0:
                print("Volume in cubic meters =", value / 1000)
            else:
                print("Volume cannot be negative.")

        elif choice == "5":
            value = float(input("Enter volume in cubic centimeters: "))
            if value >= 0:
                print("Volume in milliliters =", value)
            else:
                print("Volume cannot be negative.")

        elif choice == "6":
            value = float(input("Enter volume in milliliters: "))
            if value >= 0:
                print("Volume in cubic centimeters =", value)
            else:
                print("Volume cannot be negative.")

        elif choice == "7":
            value = float(input("Enter volume in cubic feet: "))
            if value >= 0:
                print("Volume in cubic meters =", value * 0.0283168)
            else:
                print("Volume cannot be negative.")

        elif choice == "8":
            value = float(input("Enter volume in cubic meters: "))
            if value >= 0:
                print("Volume in cubic feet =", value / 0.0283168)
            else:
                print("Volume cannot be negative.")

        elif choice == "9":
            value = float(input("Enter volume in cubic inches: "))
            if value >= 0:
                print("Volume in cubic centimeters =", value * 16.387064)
            else:
                print("Volume cannot be negative.")

        elif choice == "10":
            value = float(input("Enter volume in cubic centimeters: "))
            if value >= 0:
                print("Volume in cubic inches =", value / 16.387064)
            else:
                print("Volume cannot be negative.")

        elif choice == "11":
            print("Exiting Solid Volume Conversion System.")
            break

        else:
            print("Invalid choice. Please try again.")

solidvolumeconversion()