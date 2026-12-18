import math

def geometryformularecommendation():

    while True:
        print("\nGeometry Formula Recommendation Engine")
        print("1. Triangle Formulas")
        print("2. Circle Formulas")
        print("3. Square Formulas")
        print("4. Rectangle Formulas")
        print("5. Cube Formulas")
        print("6. Cuboid Formulas")
        print("7. Cylinder Formulas")
        print("8. Sphere Formulas")
        print("9. Cone Formulas")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nRecommended Triangle Formulas")
            print("Area = 1/2 * Base * Height")
            print("Perimeter = Side1 + Side2 + Side3")
            print("Heron's Formula = sqrt(s * (s-a) * (s-b) * (s-c))")
            print("Semi-perimeter s = (a+b+c)/2")

            base = float(input("Enter base: "))
            height = float(input("Enter height: "))

            if base > 0 and height > 0:
                print("Triangle Area:", round(0.5 * base * height, 2))
            else:
                print("Enter positive values.")

        elif choice == "2":
            print("\nRecommended Circle Formulas")
            print("Area = pi * r^2")
            print("Circumference = 2 * pi * r")
            print("Diameter = 2 * r")

            radius = float(input("Enter radius: "))

            if radius > 0:
                print("Area:", round(math.pi * radius ** 2, 2))
                print("Circumference:", round(2 * math.pi * radius, 2))
                print("Diameter:", round(2 * radius, 2))
            else:
                print("Radius must be positive.")

        elif choice == "3":
            print("\nRecommended Square Formulas")
            print("Area = side^2")
            print("Perimeter = 4 * side")
            print("Diagonal = side * sqrt(2)")

            side = float(input("Enter side: "))

            if side > 0:
                print("Area:", round(side ** 2, 2))
                print("Perimeter:", round(4 * side, 2))
                print("Diagonal:", round(side * math.sqrt(2), 2))
            else:
                print("Side must be positive.")

        elif choice == "4":
            print("\nRecommended Rectangle Formulas")
            print("Area = length * breadth")
            print("Perimeter = 2 * (length + breadth)")
            print("Diagonal = sqrt(length^2 + breadth^2)")

            length = float(input("Enter length: "))
            breadth = float(input("Enter breadth: "))

            if length > 0 and breadth > 0:
                print("Area:", round(length * breadth, 2))
                print("Perimeter:", round(2 * (length + breadth), 2))
                diagonal = math.sqrt(length ** 2 + breadth ** 2)
                print("Diagonal:", round(diagonal, 2))
            else:
                print("Dimensions must be positive.")

        elif choice == "5":
            print("\nRecommended Cube Formulas")
            print("Volume = side^3")
            print("Total Surface Area = 6 * side^2")
            print("Lateral Surface Area = 4 * side^2")

            side = float(input("Enter side: "))

            if side > 0:
                print("Volume:", round(side ** 3, 2))
                print("Total Surface Area:", round(6 * side ** 2, 2))
                print("Lateral Surface Area:", round(4 * side ** 2, 2))
            else:
                print("Side must be positive.")

        elif choice == "6":
            print("\nRecommended Cuboid Formulas")
            print("Volume = length * breadth * height")
            print("Total Surface Area = 2(lb + bh + hl)")
            print("Lateral Surface Area = 2h(l + b)")

            length = float(input("Enter length: "))
            breadth = float(input("Enter breadth: "))
            height = float(input("Enter height: "))

            if length > 0 and breadth > 0 and height > 0:
                volume = length * breadth * height
                tsa = 2 * (length * breadth + breadth * height + height * length)
                lsa = 2 * height * (length + breadth)

                print("Volume:", round(volume, 2))
                print("Total Surface Area:", round(tsa, 2))
                print("Lateral Surface Area:", round(lsa, 2))
            else:
                print("Dimensions must be positive.")

        elif choice == "7":
            print("\nRecommended Cylinder Formulas")
            print("Volume = pi * r^2 * h")
            print("Curved Surface Area = 2 * pi * r * h")
            print("Total Surface Area = 2 * pi * r * (r + h)")

            radius = float(input("Enter radius: "))
            height = float(input("Enter height: "))

            if radius > 0 and height > 0:
                volume = math.pi * radius ** 2 * height
                csa = 2 * math.pi * radius * height
                tsa = 2 * math.pi * radius * (radius + height)

                print("Volume:", round(volume, 2))
                print("Curved Surface Area:", round(csa, 2))
                print("Total Surface Area:", round(tsa, 2))
            else:
                print("Dimensions must be positive.")

        elif choice == "8":
            print("\nRecommended Sphere Formulas")
            print("Volume = 4/3 * pi * r^3")
            print("Surface Area = 4 * pi * r^2")

            radius = float(input("Enter radius: "))

            if radius > 0:
                volume = (4 / 3) * math.pi * radius ** 3
                area = 4 * math.pi * radius ** 2

                print("Volume:", round(volume, 2))
                print("Surface Area:", round(area, 2))
            else:
                print("Radius must be positive.")

        elif choice == "9":
            print("\nRecommended Cone Formulas")
            print("Slant Height = sqrt(r^2 + h^2)")
            print("Volume = 1/3 * pi * r^2 * h")
            print("Curved Surface Area = pi * r * l")
            print("Total Surface Area = pi * r * (r + l)")

            radius = float(input("Enter radius: "))
            height = float(input("Enter height: "))

            if radius > 0 and height > 0:
                slant = math.sqrt(radius ** 2 + height ** 2)
                volume = (math.pi * radius ** 2 * height) / 3
                csa = math.pi * radius * slant
                tsa = math.pi * radius * (radius + slant)

                print("Slant Height:", round(slant, 2))
                print("Volume:", round(volume, 2))
                print("Curved Surface Area:", round(csa, 2))
                print("Total Surface Area:", round(tsa, 2))
            else:
                print("Dimensions must be positive.")

        elif choice == "10":
            print("Exiting Geometry Formula Recommendation Engine.")
            break

        else:
            print("Invalid choice. Please try again.")

geometryformularecommendation()