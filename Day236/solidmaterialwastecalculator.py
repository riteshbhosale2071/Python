def solidmaterialwastecalculator():
    while True:
        print("\nSolid Material Waste Calculator")
        print("1. Calculate Material Waste")
        print("2. Calculate Waste Percentage")
        print("3. Calculate Usable Material")
        print("4. Calculate Total Material Required")
        print("5. Calculate Material Cost with Waste")
        print("6. Calculate Waste Cost")
        print("7. Calculate Reusable Waste")
        print("8. Calculate Total Waste from Multiple Materials")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            total = float(input("Enter total material: "))
            used = float(input("Enter used material: "))

            if total > 0 and 0 <= used <= total:
                waste = total - used
                print("Material Waste =", waste)
            else:
                print("Enter valid material quantities.")

        elif choice == "2":
            total = float(input("Enter total material: "))
            waste = float(input("Enter wasted material: "))

            if total > 0 and 0 <= waste <= total:
                percentage = (waste / total) * 100
                print("Waste Percentage =", percentage, "%")
            else:
                print("Enter valid material quantities.")

        elif choice == "3":
            total = float(input("Enter total material: "))
            waste = float(input("Enter wasted material: "))

            if total > 0 and 0 <= waste <= total:
                usable = total - waste
                print("Usable Material =", usable)
            else:
                print("Enter valid material quantities.")

        elif choice == "4":
            usable = float(input("Enter required usable material: "))
            waste_percent = float(input("Enter expected waste percentage: "))

            if usable > 0 and 0 <= waste_percent < 100:
                total = usable / (1 - waste_percent / 100)
                print("Total Material Required =", total)
            else:
                print("Enter valid values.")

        elif choice == "5":
            quantity = float(input("Enter total material quantity: "))
            rate = float(input("Enter cost per unit: "))
            waste_percent = float(input("Enter waste percentage: "))

            if quantity > 0 and rate > 0 and 0 <= waste_percent <= 100:
                total_cost = quantity * rate
                waste = quantity * waste_percent / 100
                usable = quantity - waste

                print("Total Material Cost =", total_cost)
                print("Wasted Material =", waste)
                print("Usable Material =", usable)
            else:
                print("Enter valid values.")

        elif choice == "6":
            waste = float(input("Enter wasted material quantity: "))
            rate = float(input("Enter cost per unit: "))

            if waste >= 0 and rate > 0:
                cost = waste * rate
                print("Material Waste Cost =", cost)
            else:
                print("Enter valid values.")

        elif choice == "7":
            waste = float(input("Enter total waste quantity: "))
            reusable_percent = float(input("Enter reusable percentage: "))

            if waste >= 0 and 0 <= reusable_percent <= 100:
                reusable = waste * reusable_percent / 100
                remaining = waste - reusable

                print("Reusable Waste =", reusable)
                print("Non-Reusable Waste =", remaining)
            else:
                print("Enter valid values.")

        elif choice == "8":
            number = int(input("Enter number of materials: "))

            if number > 0:
                total_waste = 0

                for i in range(number):
                    waste = float(input("Enter waste of material " + str(i + 1) + ": "))

                    if waste < 0:
                        print("Waste cannot be negative.")
                        total_waste = -1
                        break

                    total_waste += waste

                if total_waste >= 0:
                    print("Total Material Waste =", total_waste)
            else:
                print("Number of materials must be positive.")

        elif choice == "9":
            print("Exiting Solid Material Waste Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

solidmaterialwastecalculator()