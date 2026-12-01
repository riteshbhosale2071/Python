def watertankandcontainermanagement():
    import math

    tanks = []

    while True:
        print("\nWATER TANK AND CONTAINER MANAGEMENT SYSTEM")
        print("1. Calculate rectangular tank capacity")
        print("2. Calculate cylindrical tank capacity")
        print("3. Calculate water required to fill a tank")
        print("4. Calculate water remaining")
        print("5. Calculate tank filling time")
        print("6. Calculate tank emptying time")
        print("7. Convert water capacity units")
        print("8. Calculate water usage and cost")
        print("9. Compare two tank capacities")
        print("10. Add tank record")
        print("11. Display all tank records")
        print("12. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                length = float(input("Enter length: "))
                width = float(input("Enter width: "))
                height = float(input("Enter height: "))
                if min(length, width, height) <= 0:
                    raise ValueError("Dimensions must be positive.")
                capacity = length * width * height * 1000
                print("Tank capacity =", capacity, "litres")

            elif choice == "2":
                radius = float(input("Enter radius in metres: "))
                height = float(input("Enter height in metres: "))
                if radius <= 0 or height <= 0:
                    raise ValueError("Dimensions must be positive.")
                capacity = math.pi * radius ** 2 * height * 1000
                print("Tank capacity =", round(capacity, 2), "litres")

            elif choice == "3":
                capacity = float(input("Enter total tank capacity (litres): "))
                current = float(input("Enter current water level (litres): "))
                if capacity <= 0 or not 0 <= current <= capacity:
                    raise ValueError("Invalid tank capacity or current water level.")
                print("Water required =", capacity - current, "litres")

            elif choice == "4":
                capacity = float(input("Enter total tank capacity (litres): "))
                used = float(input("Enter water consumed (litres): "))
                if capacity <= 0 or not 0 <= used <= capacity:
                    raise ValueError("Invalid capacity or water consumption.")
                print("Water remaining =", capacity - used, "litres")
                print("Tank filled percentage =", (capacity - used) / capacity * 100, "%")

            elif choice == "5":
                required = float(input("Enter water required (litres): "))
                flow = float(input("Enter filling rate (litres per minute): "))
                if required < 0 or flow <= 0:
                    raise ValueError("Water required must be non-negative and flow rate positive.")
                print("Filling time =", required / flow, "minutes")

            elif choice == "6":
                current = float(input("Enter current water quantity (litres): "))
                flow = float(input("Enter emptying rate (litres per minute): "))
                if current < 0 or flow <= 0:
                    raise ValueError("Water quantity must be non-negative and flow rate positive.")
                print("Emptying time =", current / flow, "minutes")

            elif choice == "7":
                litres = float(input("Enter capacity in litres: "))
                if litres < 0:
                    raise ValueError("Capacity cannot be negative.")
                print("Millilitres =", litres * 1000)
                print("Cubic metres =", litres / 1000)
                print("US gallons =", litres / 3.78541)

            elif choice == "8":
                usage = float(input("Enter water usage in litres: "))
                rate = float(input("Enter cost per 1000 litres: "))
                if usage < 0 or rate < 0:
                    raise ValueError("Usage and rate cannot be negative.")
                cost = usage / 1000 * rate
                print("Water usage =", usage, "litres")
                print("Estimated water cost =", round(cost, 2))

            elif choice == "9":
                tank1 = float(input("Enter first tank capacity (litres): "))
                tank2 = float(input("Enter second tank capacity (litres): "))
                if tank1 <= 0 or tank2 <= 0:
                    raise ValueError("Tank capacities must be positive.")
                print("First tank:", tank1, "litres")
                print("Second tank:", tank2, "litres")
                print("Capacity difference =", abs(tank1 - tank2), "litres")
                if tank1 > tank2:
                    print("First tank has greater capacity.")
                elif tank2 > tank1:
                    print("Second tank has greater capacity.")
                else:
                    print("Both tanks have equal capacity.")

            elif choice == "10":
                name = input("Enter tank name or ID: ")
                capacity = float(input("Enter tank capacity (litres): "))
                current = float(input("Enter current water quantity (litres): "))
                if not name.strip() or capacity <= 0 or not 0 <= current <= capacity:
                    raise ValueError("Enter a valid name, capacity, and water quantity.")
                tanks.append({
                    "name": name,
                    "capacity": capacity,
                    "current": current
                })
                print("Tank record added successfully.")

            elif choice == "11":
                if not tanks:
                    print("No tank records available.")
                else:
                    print("\nTANK RECORDS")
                    for tank in tanks:
                        percentage = tank["current"] / tank["capacity"] * 100
                        print("\nTank:", tank["name"])
                        print("Capacity:", tank["capacity"], "litres")
                        print("Current water:", tank["current"], "litres")
                        print("Available space:", tank["capacity"] - tank["current"], "litres")
                        print("Fill level:", round(percentage, 2), "%")

            elif choice == "12":
                print("Water tank management system closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

watertankandcontainermanagement()