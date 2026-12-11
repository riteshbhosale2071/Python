import math
def trianglecircumradiuscalculator():

    while True:
        print("\nTriangle Circumradius Calculator:")
        print("1. Calculate Circumradius Using Three Sides")
        print("2. Calculate Circumradius Using Area and Sides")
        print("3. Calculate Circumradius Using Coordinates")
        print("4. Calculate Circumradius of Equilateral Triangle")
        print("5. Calculate Circumradius of Right Triangle")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter side a: "))
            b = float(input("Enter side b: "))
            c = float(input("Enter side c: "))

            if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
                print("Invalid triangle sides.")
            else:
                s = (a + b + c) / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))
                radius = (a * b * c) / (4 * area)

                print("Circumradius:", round(radius, 4))

        elif choice == "2":
            a = float(input("Enter side a: "))
            b = float(input("Enter side b: "))
            c = float(input("Enter side c: "))
            area = float(input("Enter triangle area: "))

            if a <= 0 or b <= 0 or c <= 0 or area <= 0:
                print("Enter valid positive values.")
            elif a + b <= c or a + c <= b or b + c <= a:
                print("Invalid triangle sides.")
            else:
                radius = (a * b * c) / (4 * area)
                print("Circumradius:", round(radius, 4))

        elif choice == "3":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            if area == 0:
                print("The points do not form a valid triangle.")
            else:
                a = math.sqrt((x2 - x3) ** 2 + (y2 - y3) ** 2)
                b = math.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)
                c = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

                radius = (a * b * c) / (4 * area)
                print("Circumradius:", round(radius, 4))

        elif choice == "4":
            side = float(input("Enter side of equilateral triangle: "))

            if side <= 0:
                print("Enter a positive side length.")
            else:
                radius = side / math.sqrt(3)
                print("Circumradius:", round(radius, 4))

        elif choice == "5":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a <= 0 or b <= 0:
                print("Enter positive side lengths.")
            else:
                hypotenuse = math.sqrt(a ** 2 + b ** 2)
                radius = hypotenuse / 2

                print("Hypotenuse:", round(hypotenuse, 4))
                print("Circumradius:", round(radius, 4))

        elif choice == "6":
            print("Exiting Triangle Circumradius Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglecircumradiuscalculator()