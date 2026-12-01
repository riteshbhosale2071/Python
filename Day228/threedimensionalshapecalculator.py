import math

def threedimensionalshapecalculator():
    while True:
        print("\nTHREE-DIMENSIONAL SHAPE CALCULATOR")
        print("1. Cube")
        print("2. Cuboid")
        print("3. Cylinder")
        print("4. Cone")
        print("5. Sphere")
        print("6. Hemisphere")
        print("7. Square Pyramid")
        print("8. Triangular Prism")
        print("9. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                side = float(input("Enter cube side: "))
                if side <= 0:
                    raise ValueError("Side must be positive.")
                volume = side ** 3
                surface = 6 * side ** 2
                print("Volume =", volume)
                print("Total Surface Area =", surface)
                print("Lateral Surface Area =", 4 * side ** 2)

            elif choice == "2":
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                h = float(input("Enter height: "))
                if min(l, w, h) <= 0:
                    raise ValueError("All dimensions must be positive.")
                print("Volume =", l * w * h)
                print("Total Surface Area =", 2 * (l*w + w*h + h*l))
                print("Lateral Surface Area =", 2 * h * (l + w))
                print("Space Diagonal =", math.sqrt(l**2 + w**2 + h**2))

            elif choice == "3":
                r = float(input("Enter radius: "))
                h = float(input("Enter height: "))
                if r <= 0 or h <= 0:
                    raise ValueError("Radius and height must be positive.")
                curved = 2 * math.pi * r * h
                print("Volume =", math.pi * r**2 * h)
                print("Curved Surface Area =", curved)
                print("Total Surface Area =", curved + 2 * math.pi * r**2)

            elif choice == "4":
                r = float(input("Enter radius: "))
                h = float(input("Enter height: "))
                if r <= 0 or h <= 0:
                    raise ValueError("Radius and height must be positive.")
                slant = math.hypot(r, h)
                curved = math.pi * r * slant
                print("Slant Height =", slant)
                print("Volume =", math.pi * r**2 * h / 3)
                print("Curved Surface Area =", curved)
                print("Total Surface Area =", curved + math.pi * r**2)

            elif choice == "5":
                r = float(input("Enter radius: "))
                if r <= 0:
                    raise ValueError("Radius must be positive.")
                print("Volume =", 4 * math.pi * r**3 / 3)
                print("Surface Area =", 4 * math.pi * r**2)

            elif choice == "6":
                r = float(input("Enter radius: "))
                if r <= 0:
                    raise ValueError("Radius must be positive.")
                curved = 2 * math.pi * r**2
                print("Volume =", 2 * math.pi * r**3 / 3)
                print("Curved Surface Area =", curved)
                print("Total Surface Area =", curved + math.pi * r**2)

            elif choice == "7":
                base = float(input("Enter square base side: "))
                height = float(input("Enter vertical height: "))
                if base <= 0 or height <= 0:
                    raise ValueError("Dimensions must be positive.")
                slant = math.hypot(height, base / 2)
                base_area = base ** 2
                lateral = 2 * base * slant
                print("Slant Height =", slant)
                print("Volume =", base_area * height / 3)
                print("Lateral Surface Area =", lateral)
                print("Total Surface Area =", lateral + base_area)

            elif choice == "8":
                base = float(input("Enter triangular base area: "))
                perimeter = float(input("Enter triangular base perimeter: "))
                length = float(input("Enter prism length: "))
                if min(base, perimeter, length) <= 0:
                    raise ValueError("All measurements must be positive.")
                lateral = perimeter * length
                print("Volume =", base * length)
                print("Lateral Surface Area =", lateral)
                print("Total Surface Area =", lateral + 2 * base)

            elif choice == "9":
                print("Calculator closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

threedimensionalshapecalculator()