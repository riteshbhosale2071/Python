import math

def circlefamily():

    while True:
        print("Circle Family Generator :")
        print("1. Generate Circles with Same Center")
        print("2. Generate Circles with Same Radius")
        print("3. Generate Concentric Circles")
        print("4. Generate Circles with Different Centers and Radii")
        print("5. Calculate Circle Family Properties")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x = float(input("Enter common center X-coordinate: "))
            y = float(input("Enter common center Y-coordinate: "))
            n = int(input("Enter number of circles: "))

            if n <= 0:
                print("Number of circles must be positive.")
            else:
                for i in range(n):
                    r = float(input("Enter radius of circle " + str(i + 1) + ": "))

                    if r <= 0:
                        print("Radius must be positive.")
                    else:
                        area = math.pi * r ** 2
                        circumference = 2 * math.pi * r
                        print("Circle", i + 1, ": Center =", (x, y))
                        print("Radius:", round(r, 2))
                        print("Area:", round(area, 2))
                        print("Circumference:", round(circumference, 2))

        elif choice == "2":
            r = float(input("Enter common radius: "))
            n = int(input("Enter number of circles: "))

            if r <= 0 or n <= 0:
                print("Enter positive radius and number of circles.")
            else:
                for i in range(n):
                    x = float(input("Enter X-coordinate of center: "))
                    y = float(input("Enter Y-coordinate of center: "))
                    print("Circle", i + 1, ": Center =", (x, y))
                    print("Radius:", r)
                    print("Area:", round(math.pi * r ** 2, 2))

        elif choice == "3":
            x = float(input("Enter common center X-coordinate: "))
            y = float(input("Enter common center Y-coordinate: "))
            n = int(input("Enter number of concentric circles: "))

            if n <= 0:
                print("Number of circles must be positive.")
            else:
                for i in range(n):
                    r = float(input("Enter radius of circle " + str(i + 1) + ": "))

                    if r <= 0:
                        print("Radius must be positive.")
                    else:
                        print("Circle", i + 1, ": Center =", (x, y))
                        print("Radius:", r)
                        print("Area:", round(math.pi * r ** 2, 2))

        elif choice == "4":
            n = int(input("Enter number of circles: "))

            if n <= 0:
                print("Number of circles must be positive.")
            else:
                for i in range(n):
                    print("\nCircle", i + 1)
                    x = float(input("Enter center X-coordinate: "))
                    y = float(input("Enter center Y-coordinate: "))
                    r = float(input("Enter radius: "))

                    if r <= 0:
                        print("Radius must be positive.")
                    else:
                        print("Center:", (x, y))
                        print("Radius:", r)
                        print("Area:", round(math.pi * r ** 2, 2))
                        print("Circumference:", round(2 * math.pi * r, 2))

        elif choice == "5":
            n = int(input("Enter number of circles: "))

            if n <= 0:
                print("Number of circles must be positive.")
            else:
                total_area = 0

                for i in range(n):
                    r = float(input("Enter radius of circle " + str(i + 1) + ": "))

                    if r <= 0:
                        print("Radius must be positive.")
                    else:
                        area = math.pi * r ** 2
                        total_area += area
                        print("Circle", i + 1, "Area:", round(area, 2))
                        print("Circumference:", round(2 * math.pi * r, 2))

                print("Total area of valid circles:", round(total_area, 2))

        elif choice == "6":
            print("Exiting Circle Family Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

circlefamily()