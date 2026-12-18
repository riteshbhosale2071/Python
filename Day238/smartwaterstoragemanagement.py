import math

def smartwaterstoragemanagement():

    while True:
        print("\nSmart Water Storage Management System")
        print("1. Calculate Cuboid Tank Capacity")
        print("2. Calculate Cylindrical Tank Capacity")
        print("3. Calculate Water Storage Level")
        print("4. Calculate Water Filling Time")
        print("5. Calculate Water Usage")
        print("6. Calculate Remaining Water")
        print("7. Calculate Tank Filling Percentage")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            length = float(input("Enter tank length: "))
            breadth = float(input("Enter tank breadth: "))
            height = float(input("Enter tank height: "))

            if length > 0 and breadth > 0 and height > 0:
                capacity = length * breadth * height
                print("Tank Capacity:", round(capacity, 2), "cubic units")
                print("Capacity in Litres:", round(capacity * 1000, 2))
            else:
                print("Enter positive dimensions.")

        elif choice == "2":
            radius = float(input("Enter tank radius: "))
            height = float(input("Enter tank height: "))

            if radius > 0 and height > 0:
                capacity = math.pi * radius ** 2 * height
                print("Tank Capacity:", round(capacity, 2), "cubic units")
                print("Capacity in Litres:", round(capacity * 1000, 2))
            else:
                print("Enter positive dimensions.")

        elif choice == "3":
            length = float(input("Enter tank length: "))
            breadth = float(input("Enter tank breadth: "))
            water_height = float(input("Enter current water height: "))

            if length > 0 and breadth > 0 and water_height >= 0:
                volume = length * breadth * water_height
                print("Stored Water:", round(volume, 2), "cubic units")
                print("Stored Water in Litres:", round(volume * 1000, 2))
            else:
                print("Enter valid dimensions and water height.")

        elif choice == "4":
            capacity = float(input("Enter required water quantity in litres: "))
            flow_rate = float(input("Enter filling rate in litres per minute: "))

            if capacity > 0 and flow_rate > 0:
                time = capacity / flow_rate
                print("Water Filling Time:", round(time, 2), "minutes")
            else:
                print("Enter positive values.")

        elif choice == "5":
            initial = float(input("Enter initial water quantity in litres: "))
            remaining = float(input("Enter remaining water quantity in litres: "))

            if initial > 0 and 0 <= remaining <= initial:
                used = initial - remaining
                print("Water Used:", round(used, 2), "litres")
            else:
                print("Enter valid water quantities.")

        elif choice == "6":
            stored = float(input("Enter total stored water in litres: "))
            used = float(input("Enter water consumed in litres: "))

            if stored >= 0 and 0 <= used <= stored:
                remaining = stored - used
                print("Remaining Water:", round(remaining, 2), "litres")
            else:
                print("Enter valid water quantities.")

        elif choice == "7":
            capacity = float(input("Enter total tank capacity in litres: "))
            water = float(input("Enter current water quantity in litres: "))

            if capacity > 0 and 0 <= water <= capacity:
                percentage = (water / capacity) * 100
                print("Tank Filling Percentage:", round(percentage, 2), "%")
            else:
                print("Enter valid capacity and water quantity.")

        elif choice == "8":
            print("Exiting Smart Water Storage Management System.")
            break

        else:
            print("Invalid choice. Please try again.")

smartwaterstoragemanagement()