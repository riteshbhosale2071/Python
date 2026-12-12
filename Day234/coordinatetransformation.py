import math

def coordinatetransformation():

    while True:
        print("\nCoordinate Transformation Simulator:")
        print("1. Translation of a Point")
        print("2. Reflection of a Point")
        print("3. Rotation of a Point")
        print("4. Scaling of a Point")
        print("5. Shearing of a Point")
        print("6. Apply Multiple Transformations")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x = float(input("Enter x coordinate: "))
            y = float(input("Enter y coordinate: "))
            tx = float(input("Enter translation along X-axis: "))
            ty = float(input("Enter translation along Y-axis: "))

            new_x = x + tx
            new_y = y + ty

            print("Translated Coordinate:", (new_x, new_y))

        elif choice == "2":
            x = float(input("Enter x coordinate: "))
            y = float(input("Enter y coordinate: "))

            print("1. Reflection about X-axis")
            print("2. Reflection about Y-axis")
            print("3. Reflection about Origin")
            print("4. Reflection about Line y = x")

            option = input("Enter reflection choice: ")

            if option == "1":
                print("Reflected Coordinate:", (x, -y))
            elif option == "2":
                print("Reflected Coordinate:", (-x, y))
            elif option == "3":
                print("Reflected Coordinate:", (-x, -y))
            elif option == "4":
                print("Reflected Coordinate:", (y, x))
            else:
                print("Invalid reflection choice.")

        elif choice == "3":
            x = float(input("Enter x coordinate: "))
            y = float(input("Enter y coordinate: "))
            angle = float(input("Enter rotation angle in degrees: "))

            radians = math.radians(angle)

            new_x = x * math.cos(radians) - y * math.sin(radians)
            new_y = x * math.sin(radians) + y * math.cos(radians)

            print("Rotated Coordinate:",
                  (round(new_x, 4), round(new_y, 4)))

        elif choice == "4":
            x = float(input("Enter x coordinate: "))
            y = float(input("Enter y coordinate: "))
            sx = float(input("Enter scaling factor along X-axis: "))
            sy = float(input("Enter scaling factor along Y-axis: "))

            new_x = x * sx
            new_y = y * sy

            print("Scaled Coordinate:", (new_x, new_y))

        elif choice == "5":
            x = float(input("Enter x coordinate: "))
            y = float(input("Enter y coordinate: "))
            shx = float(input("Enter X-axis shear factor: "))
            shy = float(input("Enter Y-axis shear factor: "))

            new_x = x + shx * y
            new_y = y + shy * x

            print("Sheared Coordinate:", (new_x, new_y))

        elif choice == "6":
            x = float(input("Enter x coordinate: "))
            y = float(input("Enter y coordinate: "))

            print("\nSelect Transformation:")
            print("1. Translation")
            print("2. Reflection about Origin")
            print("3. Rotation")
            print("4. Scaling")

            option = input("Enter transformation choice: ")

            if option == "1":
                tx = float(input("Enter translation along X-axis: "))
                ty = float(input("Enter translation along Y-axis: "))
                x = x + tx
                y = y + ty

            elif option == "2":
                x = -x
                y = -y

            elif option == "3":
                angle = float(input("Enter rotation angle in degrees: "))
                radians = math.radians(angle)

                new_x = x * math.cos(radians) - y * math.sin(radians)
                new_y = x * math.sin(radians) + y * math.cos(radians)

                x = new_x
                y = new_y

            elif option == "4":
                sx = float(input("Enter X scaling factor: "))
                sy = float(input("Enter Y scaling factor: "))
                x = x * sx
                y = y * sy

            else:
                print("Invalid transformation choice.")
                continue

            print("Final Transformed Coordinate:",
                  (round(x, 4), round(y, 4)))

        elif choice == "7":
            print("Exiting Coordinate Transformation Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

coordinatetransformation()