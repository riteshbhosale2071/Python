import math

def pythagoreantheoremapplication():

    while True:
        print("\nPythagorean Theorem Application Suite")
        print("1. Calculate Hypotenuse")
        print("2. Calculate Missing Base")
        print("3. Calculate Missing Perpendicular")
        print("4. Verify Pythagorean Theorem")
        print("5. Calculate Diagonal of Rectangle")
        print("6. Calculate Ladder Height")
        print("7. Calculate Distance Between Two Points")
        print("8. Calculate Square Diagonal")
        print("9. Find All Sides of Right Triangle")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                c = math.sqrt(a ** 2 + b ** 2)
                print("Hypotenuse =", c)
            else:
                print("Sides must be positive.")

        elif choice == "2":
            c = float(input("Enter hypotenuse: "))
            b = float(input("Enter known perpendicular side: "))

            if c > 0 and b > 0 and c > b:
                a = math.sqrt(c ** 2 - b ** 2)
                print("Missing Base =", a)
            else:
                print("Hypotenuse must be greater than the known side.")

        elif choice == "3":
            c = float(input("Enter hypotenuse: "))
            a = float(input("Enter known base: "))

            if c > 0 and a > 0 and c > a:
                b = math.sqrt(c ** 2 - a ** 2)
                print("Missing Perpendicular =", b)
            else:
                print("Hypotenuse must be greater than the known side.")

        elif choice == "4":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter hypotenuse: "))

            if a > 0 and b > 0 and c > 0:
                if math.isclose(a ** 2 + b ** 2, c ** 2, rel_tol=1e-6):
                    print("Pythagorean Theorem is satisfied.")
                else:
                    print("Pythagorean Theorem is not satisfied.")
            else:
                print("All sides must be positive.")

        elif choice == "5":
            length = float(input("Enter rectangle length: "))
            width = float(input("Enter rectangle width: "))

            if length > 0 and width > 0:
                diagonal = math.sqrt(length ** 2 + width ** 2)
                print("Rectangle Diagonal =", diagonal)
            else:
                print("Dimensions must be positive.")

        elif choice == "6":
            ladder = float(input("Enter ladder length: "))
            distance = float(input("Enter distance from wall: "))

            if ladder > 0 and distance > 0 and ladder > distance:
                height = math.sqrt(ladder ** 2 - distance ** 2)
                print("Height Reached by Ladder =", height)
            else:
                print("Ladder length must be greater than distance.")

        elif choice == "7":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))

            distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            print("Distance Between Points =", distance)

        elif choice == "8":
            side = float(input("Enter square side: "))

            if side > 0:
                diagonal = side * math.sqrt(2)
                print("Square Diagonal =", diagonal)
            else:
                print("Side must be positive.")

        elif choice == "9":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                c = math.sqrt(a ** 2 + b ** 2)
                print("First Side =", a)
                print("Second Side =", b)
                print("Hypotenuse =", c)
            else:
                print("Sides must be positive.")

        elif choice == "10":
            print("Exiting Pythagorean Theorem Application Suite.")
            break

        else:
            print("Invalid choice. Please try again.")

pythagoreantheoremapplication()