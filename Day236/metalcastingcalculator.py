import math

def metalcastingcalculator():

    while True:
        print("\nMetal Casting Calculator")
        print("1. Calculate Casting Volume")
        print("2. Calculate Metal Required")
        print("3. Calculate Casting Weight")
        print("4. Calculate Metal Cost")
        print("5. Calculate Volume with Shrinkage Allowance")
        print("6. Calculate Metal Required with Wastage")
        print("7. Calculate Number of Castings")
        print("8. Calculate Casting Dimensions")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            length = float(input("Enter length: "))
            width = float(input("Enter width: "))
            height = float(input("Enter height: "))

            if length > 0 and width > 0 and height > 0:
                volume = length * width * height
                print("Casting Volume =", volume)
            else:
                print("Dimensions must be positive.")

        elif choice == "2":
            volume = float(input("Enter casting volume: "))
            density = float(input("Enter metal density: "))

            if volume > 0 and density > 0:
                mass = volume * density
                print("Metal Required =", mass)
            else:
                print("Volume and density must be positive.")

        elif choice == "3":
            volume = float(input("Enter casting volume: "))
            density = float(input("Enter metal density: "))

            if volume > 0 and density > 0:
                weight = volume * density
                print("Casting Weight =", weight)
            else:
                print("Volume and density must be positive.")

        elif choice == "4":
            mass = float(input("Enter metal mass: "))
            rate = float(input("Enter cost per unit mass: "))

            if mass > 0 and rate > 0:
                cost = mass * rate
                print("Total Metal Cost =", cost)
            else:
                print("Mass and rate must be positive.")

        elif choice == "5":
            volume = float(input("Enter original casting volume: "))
            shrinkage = float(input("Enter shrinkage percentage: "))

            if volume > 0 and 0 <= shrinkage < 100:
                required_volume = volume * (1 + shrinkage / 100)
                print("Volume with Shrinkage Allowance =", required_volume)
            else:
                print("Enter valid volume and shrinkage percentage.")

        elif choice == "6":
            volume = float(input("Enter casting volume: "))
            wastage = float(input("Enter wastage percentage: "))

            if volume > 0 and 0 <= wastage < 100:
                required = volume / (1 - wastage / 100)
                print("Metal Required with Wastage =", required)
            else:
                print("Enter valid volume and wastage percentage.")

        elif choice == "7":
            total_metal = float(input("Enter total available metal: "))
            each_casting = float(input("Enter metal required per casting: "))

            if total_metal > 0 and each_casting > 0:
                number = int(total_metal // each_casting)
                remaining = total_metal - number * each_casting

                print("Number of Castings =", number)
                print("Remaining Metal =", remaining)
            else:
                print("Metal quantities must be positive.")

        elif choice == "8":
            volume = float(input("Enter casting volume: "))
            length = float(input("Enter length: "))
            width = float(input("Enter width: "))

            if volume > 0 and length > 0 and width > 0:
                height = volume / (length * width)
                print("Required Height =", height)
            else:
                print("Values must be positive.")

        elif choice == "9":
            print("Exiting Metal Casting Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

metalcastingcalculator()