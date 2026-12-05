import math

def circletangencypointcalculator():

    while True:
        print("Circle Tangency Point Calculator :")
        print("1. Calculate External Tangency Point")
        print("2. Calculate Internal Tangency Point")
        print("3. Find Distance Between Centers")
        print("4. Verify External Tangency")
        print("5. Verify Internal Tangency")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter first circle center X-coordinate: "))
            y1 = float(input("Enter first circle center Y-coordinate: "))
            r1 = float(input("Enter first circle radius: "))
            x2 = float(input("Enter second circle center X-coordinate: "))
            y2 = float(input("Enter second circle center Y-coordinate: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 <= 0 or r2 <= 0:
                print("Radii must be positive.")
            else:
                d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

                if abs(d - (r1 + r2)) < 0.000001 and d > 0:
                    tx = x1 + (r1 / d) * (x2 - x1)
                    ty = y1 + (r1 / d) * (y2 - y1)
                    print("External tangency point:", (round(tx, 2), round(ty, 2)))
                else:
                    print("Circles are not externally tangent.")

        elif choice == "2":
            x1 = float(input("Enter first circle center X-coordinate: "))
            y1 = float(input("Enter first circle center Y-coordinate: "))
            r1 = float(input("Enter first circle radius: "))
            x2 = float(input("Enter second circle center X-coordinate: "))
            y2 = float(input("Enter second circle center Y-coordinate: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 <= 0 or r2 <= 0:
                print("Radii must be positive.")
            else:
                d = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

                if abs(d - abs(r1 - r2)) < 0.000001 and d > 0:
                    tx = x1 + (r1 / d) * (x2 - x1)
                    ty = y1 + (r1 / d) * (y2 - y1)
                    print("Internal tangency point:", (round(tx, 2), round(ty, 2)))
                else:
                    print("Circles are not internally tangent.")

        elif choice == "3":
            x1 = float(input("Enter first circle center X-coordinate: "))
            y1 = float(input("Enter first circle center Y-coordinate: "))
            x2 = float(input("Enter second circle center X-coordinate: "))
            y2 = float(input("Enter second circle center Y-coordinate: "))

            distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
            print("Distance between centers:", round(distance, 2))

        elif choice == "4":
            r1 = float(input("Enter first circle radius: "))
            r2 = float(input("Enter second circle radius: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d < 0:
                print("Enter valid values.")
            elif abs(d - (r1 + r2)) < 0.000001:
                print("Circles are externally tangent.")
            else:
                print("Circles are not externally tangent.")

        elif choice == "5":
            r1 = float(input("Enter first circle radius: "))
            r2 = float(input("Enter second circle radius: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d < 0:
                print("Enter valid values.")
            elif d > 0 and abs(d - abs(r1 - r2)) < 0.000001:
                print("Circles are internally tangent.")
            else:
                print("Circles are not internally tangent.")

        elif choice == "6":
            print("Exiting Circle Tangency Point Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

circletangencypointcalculator()