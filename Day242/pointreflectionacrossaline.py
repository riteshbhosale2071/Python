import math

def pointreflectionacrossaline():

    while True:
        print("\nPoint Reflection Across a Line")
        print("1. Reflect Point Across X-Axis")
        print("2. Reflect Point Across Y-Axis")
        print("3. Reflect Point Across Line y = x")
        print("4. Reflect Point Across Line y = -x")
        print("5. Reflect Point Across Horizontal Line")
        print("6. Reflect Point Across Vertical Line")
        print("7. Reflect Point Across General Line")
        print("8. Verify Reflection Property")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "9":
            print("Exiting Point Reflection Across a Line.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            x = float(input("Enter point x-coordinate: "))
            y = float(input("Enter point y-coordinate: "))

            if choice == "1":
                rx = x
                ry = -y

            elif choice == "2":
                rx = -x
                ry = y

            elif choice == "3":
                rx = y
                ry = x

            elif choice == "4":
                rx = -y
                ry = -x

            elif choice == "5":
                k = float(input("Enter value of k for line y = k: "))

                rx = x
                ry = 2 * k - y

            elif choice == "6":
                k = float(input("Enter value of k for line x = k: "))

                rx = 2 * k - x
                ry = y

            elif choice == "7" or choice == "8":
                print("General Line Equation: ax + by + c = 0")

                a = float(input("Enter coefficient a: "))
                b = float(input("Enter coefficient b: "))
                c = float(input("Enter coefficient c: "))

                if a == 0 and b == 0:
                    print("Invalid line equation.")
                    continue

                d = (a * x + b * y + c) / (a ** 2 + b ** 2)

                rx = x - 2 * a * d
                ry = y - 2 * b * d

            print("\nOriginal Point:", (x, y))
            print("Reflected Point:", (round(rx, 4), round(ry, 4)))

            distance = math.hypot(rx - x, ry - y)

            print("Distance Between Points:", round(distance, 4))

            if choice == "8":
                mx = (x + rx) / 2
                my = (y + ry) / 2

                original_distance = abs(a * x + b * y + c) / math.hypot(a, b)
                reflected_distance = abs(a * rx + b * ry + c) / math.hypot(a, b)

                midpoint_check = a * mx + b * my + c

                dot_product = (rx - x) * b - (ry - y) * a

                print("\nReflection Verification")
                print("Midpoint:", (round(mx, 4), round(my, 4)))
                print("Original Point Distance from Line:",
                      round(original_distance, 4))
                print("Reflected Point Distance from Line:",
                      round(reflected_distance, 4))

                if (math.isclose(original_distance, reflected_distance, abs_tol=1e-6) and
                    math.isclose(midpoint_check, 0, abs_tol=1e-6) and
                    math.isclose(dot_product, 0, abs_tol=1e-6)):

                    print("Reflection Property Verified!")

                    if math.isclose(distance, 0, abs_tol=1e-9):
                        print("The original point lies on the reflection line.")
                        print("The reflected point remains unchanged.")
                    else:
                        print("Both points are equidistant from the line.")
                        print("The midpoint lies on the reflection line.")
                        print("The joining segment is perpendicular to the line.")

                else:
                    print("Reflection Property Not Verified.")

        else:
            print("Invalid choice. Please try again.")

pointreflectionacrossaline()