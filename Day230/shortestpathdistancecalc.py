import math

def shortestpathdistancecalc():
    while True:
        print("Shortest Path Distance Calculator :")
        print("1. Find shortest path between two points")
        print("2. Find diagonal shortest path in a rectangle")
        print("3. Find shortest path in a right triangle")
        print("4. Find distance using coordinates")
        print("5. Compare direct path and alternate path")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x = float(input("Enter horizontal distance: "))
            y = float(input("Enter vertical distance: "))

            if x >= 0 and y >= 0 and (x > 0 or y > 0):
                distance = math.sqrt(x**2 + y**2)
                print("Shortest path distance =", round(distance, 2))
            else:
                print("Enter valid distances.")

        elif choice == "2":
            length = float(input("Enter rectangle length: "))
            width = float(input("Enter rectangle width: "))

            if length > 0 and width > 0:
                distance = math.sqrt(length**2 + width**2)
                print("Shortest diagonal path =", round(distance, 2))
            else:
                print("Dimensions must be positive.")

        elif choice == "3":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                distance = math.sqrt(a**2 + b**2)
                print("Shortest path (hypotenuse) =", round(distance, 2))
            else:
                print("Sides must be positive.")

        elif choice == "4":
            x1 = float(input("Enter starting point x-coordinate: "))
            y1 = float(input("Enter starting point y-coordinate: "))
            x2 = float(input("Enter destination x-coordinate: "))
            y2 = float(input("Enter destination y-coordinate: "))

            distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            print("Shortest distance =", round(distance, 2))

        elif choice == "5":
            x = float(input("Enter horizontal distance: "))
            y = float(input("Enter vertical distance: "))

            if x >= 0 and y >= 0 and (x > 0 or y > 0):
                direct = math.sqrt(x**2 + y**2)
                alternate = x + y

                print("Direct path distance =", round(direct, 2))
                print("Alternate path distance =", round(alternate, 2))
                print("Distance saved =", round(alternate - direct, 2))
            else:
                print("Enter valid distances.")

        elif choice == "6":
            print("Exiting calculator.")
            break

        else:
            print("Invalid choice. Try again.")

shortestpathdistancecalc()