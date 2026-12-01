import math

def completemensurationproblem():

    while True:
        print("\nCOMPLETE MENSURATION PROBLEM SOLVER")
        print("1. Square")
        print("2. Rectangle")
        print("3. Triangle")
        print("4. Equilateral Triangle")
        print("5. Parallelogram")
        print("6. Rhombus")
        print("7. Trapezium")
        print("8. Circle")
        print("9. Cube")
        print("10. Cuboid")
        print("11. Cylinder")
        print("12. Cone")
        print("13. Sphere")
        print("14. Hemisphere")
        print("15. Square Pyramid")
        print("16. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                side = float(input("Enter side: "))
                if side <= 0:
                    raise ValueError("Side must be positive.")
                print("Area =", side ** 2)
                print("Perimeter =", 4 * side)

            elif choice == "2":
                length = float(input("Enter length: "))
                width = float(input("Enter width: "))
                if min(length, width) <= 0:
                    raise ValueError("Dimensions must be positive.")
                print("Area =", length * width)
                print("Perimeter =", 2 * (length + width))
                print("Diagonal =", math.hypot(length, width))

            elif choice == "3":
                a = float(input("Enter first side: "))
                b = float(input("Enter second side: "))
                c = float(input("Enter third side: "))
                if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
                    raise ValueError("Invalid triangle sides.")
                s = (a + b + c) / 2
                area = math.sqrt(s * (s-a) * (s-b) * (s-c))
                print("Area =", area)
                print("Perimeter =", a + b + c)
                print("Semi-perimeter =", s)

            elif choice == "4":
                side = float(input("Enter side: "))
                if side <= 0:
                    raise ValueError("Side must be positive.")
                print("Area =", math.sqrt(3) * side ** 2 / 4)
                print("Perimeter =", 3 * side)
                print("Height =", math.sqrt(3) * side / 2)

            elif choice == "5":
                base = float(input("Enter base: "))
                side = float(input("Enter side: "))
                height = float(input("Enter perpendicular height: "))
                if min(base, side, height) <= 0:
                    raise ValueError("Measurements must be positive.")
                print("Area =", base * height)
                print("Perimeter =", 2 * (base + side))

            elif choice == "6":
                d1 = float(input("Enter first diagonal: "))
                d2 = float(input("Enter second diagonal: "))
                side = float(input("Enter side length: "))
                if min(d1, d2, side) <= 0:
                    raise ValueError("Measurements must be positive.")
                print("Area =", d1 * d2 / 2)
                print("Perimeter =", 4 * side)

            elif choice == "7":
                a = float(input("Enter first parallel side: "))
                b = float(input("Enter second parallel side: "))
                c = float(input("Enter third side: "))
                d = float(input("Enter fourth side: "))
                height = float(input("Enter perpendicular height: "))
                if min(a, b, c, d, height) <= 0:
                    raise ValueError("Measurements must be positive.")
                print("Area =", (a + b) * height / 2)
                print("Perimeter =", a + b + c + d)

            elif choice == "8":
                r = float(input("Enter radius: "))
                if r <= 0:
                    raise ValueError("Radius must be positive.")
                print("Area =", math.pi * r ** 2)
                print("Circumference =", 2 * math.pi * r)
                print("Diameter =", 2 * r)

            elif choice == "9":
                a = float(input("Enter cube side: "))
                if a <= 0:
                    raise ValueError("Side must be positive.")
                print("Volume =", a ** 3)
                print("Lateral Surface Area =", 4 * a ** 2)
                print("Total Surface Area =", 6 * a ** 2)
                print("Space Diagonal =", a * math.sqrt(3))

            elif choice == "10":
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                h = float(input("Enter height: "))
                if min(l, w, h) <= 0:
                    raise ValueError("Dimensions must be positive.")
                print("Volume =", l * w * h)
                print("Lateral Surface Area =", 2 * h * (l + w))
                print("Total Surface Area =", 2 * (l*w + w*h + h*l))
                print("Space Diagonal =", math.sqrt(l**2 + w**2 + h**2))

            elif choice == "11":
                r = float(input("Enter radius: "))
                h = float(input("Enter height: "))
                if r <= 0 or h <= 0:
                    raise ValueError("Dimensions must be positive.")
                curved = 2 * math.pi * r * h
                print("Volume =", math.pi * r**2 * h)
                print("Curved Surface Area =", curved)
                print("Total Surface Area =", curved + 2 * math.pi * r**2)

            elif choice == "12":
                r = float(input("Enter radius: "))
                h = float(input("Enter height: "))
                if r <= 0 or h <= 0:
                    raise ValueError("Dimensions must be positive.")
                slant = math.hypot(r, h)
                curved = math.pi * r * slant
                print("Slant Height =", slant)
                print("Volume =", math.pi * r**2 * h / 3)
                print("Curved Surface Area =", curved)
                print("Total Surface Area =", curved + math.pi * r**2)

            elif choice == "13":
                r = float(input("Enter radius: "))
                if r <= 0:
                    raise ValueError("Radius must be positive.")
                print("Volume =", 4 * math.pi * r**3 / 3)
                print("Surface Area =", 4 * math.pi * r**2)

            elif choice == "14":
                r = float(input("Enter radius: "))
                if r <= 0:
                    raise ValueError("Radius must be positive.")
                print("Volume =", 2 * math.pi * r**3 / 3)
                print("Curved Surface Area =", 2 * math.pi * r**2)
                print("Total Surface Area =", 3 * math.pi * r**2)

            elif choice == "15":
                base = float(input("Enter square base side: "))
                height = float(input("Enter vertical height: "))
                if base <= 0 or height <= 0:
                    raise ValueError("Dimensions must be positive.")
                slant = math.hypot(height, base / 2)
                lateral = 2 * base * slant
                print("Slant Height =", slant)
                print("Volume =", base ** 2 * height / 3)
                print("Lateral Surface Area =", lateral)
                print("Total Surface Area =", lateral + base ** 2)

            elif choice == "16":
                print("Mensuration problem solver closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

completemensurationproblem()