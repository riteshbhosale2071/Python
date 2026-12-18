import math

def threedsolidmanufacturingcost():

    while True:
        print("\n3D Solid Manufacturing Cost Estimator")
        print("1. Cube Manufacturing Cost")
        print("2. Cuboid Manufacturing Cost")
        print("3. Cylinder Manufacturing Cost")
        print("4. Sphere Manufacturing Cost")
        print("5. Cone Manufacturing Cost")
        print("6. Hemisphere Manufacturing Cost")
        print("7. Calculate Total Manufacturing Cost")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            side = float(input("Enter side length: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))

            if side > 0 and rate > 0 and quantity > 0:
                volume = side ** 3
                cost = volume * rate * quantity
                print("Volume of one cube:", round(volume, 2))
                print("Total Manufacturing Cost:", round(cost, 2))
            else:
                print("Enter positive values.")

        elif choice == "2":
            length = float(input("Enter length: "))
            breadth = float(input("Enter breadth: "))
            height = float(input("Enter height: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))

            if length > 0 and breadth > 0 and height > 0 and rate > 0 and quantity > 0:
                volume = length * breadth * height
                cost = volume * rate * quantity
                print("Volume of one cuboid:", round(volume, 2))
                print("Total Manufacturing Cost:", round(cost, 2))
            else:
                print("Enter positive values.")

        elif choice == "3":
            radius = float(input("Enter radius: "))
            height = float(input("Enter height: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))

            if radius > 0 and height > 0 and rate > 0 and quantity > 0:
                volume = math.pi * radius ** 2 * height
                cost = volume * rate * quantity
                print("Volume of one cylinder:", round(volume, 2))
                print("Total Manufacturing Cost:", round(cost, 2))
            else:
                print("Enter positive values.")

        elif choice == "4":
            radius = float(input("Enter radius: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))

            if radius > 0 and rate > 0 and quantity > 0:
                volume = (4 / 3) * math.pi * radius ** 3
                cost = volume * rate * quantity
                print("Volume of one sphere:", round(volume, 2))
                print("Total Manufacturing Cost:", round(cost, 2))
            else:
                print("Enter positive values.")

        elif choice == "5":
            radius = float(input("Enter radius: "))
            height = float(input("Enter height: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))

            if radius > 0 and height > 0 and rate > 0 and quantity > 0:
                volume = (math.pi * radius ** 2 * height) / 3
                cost = volume * rate * quantity
                print("Volume of one cone:", round(volume, 2))
                print("Total Manufacturing Cost:", round(cost, 2))
            else:
                print("Enter positive values.")

        elif choice == "6":
            radius = float(input("Enter radius: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))

            if radius > 0 and rate > 0 and quantity > 0:
                volume = (2 / 3) * math.pi * radius ** 3
                cost = volume * rate * quantity
                print("Volume of one hemisphere:", round(volume, 2))
                print("Total Manufacturing Cost:", round(cost, 2))
            else:
                print("Enter positive values.")

        elif choice == "7":
            volume = float(input("Enter total material volume: "))
            rate = float(input("Enter cost per unit volume: "))
            quantity = int(input("Enter quantity: "))
            extra_cost = float(input("Enter additional manufacturing cost: "))

            if volume > 0 and rate > 0 and quantity > 0 and extra_cost >= 0:
                material_cost = volume * rate * quantity
                total_cost = material_cost + extra_cost

                print("Total Material Cost:", round(material_cost, 2))
                print("Additional Manufacturing Cost:", round(extra_cost, 2))
                print("Total Manufacturing Cost:", round(total_cost, 2))
            else:
                print("Enter valid positive values.")

        elif choice == "8":
            print("Exiting 3D Solid Manufacturing Cost Estimator.")
            break

        else:
            print("Invalid choice. Please try again.")

threedsolidmanufacturingcost()