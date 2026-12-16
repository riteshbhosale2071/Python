import math

def trianglegeometryresearchapp():

    while True:
        print("\nTriangle Geometry Research Application")
        print("1. Calculate Triangle Area using Heron's Formula")
        print("2. Calculate Perimeter")
        print("3. Calculate Three Angles")
        print("4. Calculate Median Lengths")
        print("5. Calculate Triangle Inradius")
        print("6. Calculate Triangle Circumradius")
        print("7. Calculate Triangle Altitude")
        print("8. Check Triangle Type")
        print("9. Verify Triangle Inequality")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                s = (a + b + c) / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))
                print("Triangle Area =", area)
            else:
                print("Invalid triangle sides.")

        elif choice == "2":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                print("Perimeter =", a + b + c)
            else:
                print("Invalid triangle sides.")

        elif choice == "3":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                angle_a = math.degrees(math.acos((b ** 2 + c ** 2 - a ** 2) / (2 * b * c)))
                angle_b = math.degrees(math.acos((a ** 2 + c ** 2 - b ** 2) / (2 * a * c)))
                angle_c = 180 - angle_a - angle_b

                print("Angle A =", angle_a, "degrees")
                print("Angle B =", angle_b, "degrees")
                print("Angle C =", angle_c, "degrees")
            else:
                print("Invalid triangle sides.")

        elif choice == "4":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                median_a = 0.5 * math.sqrt(2 * b ** 2 + 2 * c ** 2 - a ** 2)
                median_b = 0.5 * math.sqrt(2 * a ** 2 + 2 * c ** 2 - b ** 2)
                median_c = 0.5 * math.sqrt(2 * a ** 2 + 2 * b ** 2 - c ** 2)

                print("Median from A =", median_a)
                print("Median from B =", median_b)
                print("Median from C =", median_c)
            else:
                print("Invalid triangle sides.")

        elif choice == "5":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                s = (a + b + c) / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))
                radius = area / s
                print("Inradius =", radius)
            else:
                print("Invalid triangle sides.")

        elif choice == "6":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                s = (a + b + c) / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))
                radius = (a * b * c) / (4 * area)
                print("Circumradius =", radius)
            else:
                print("Invalid triangle sides.")

        elif choice == "7":
            base = float(input("Enter base length: "))
            area = float(input("Enter triangle area: "))

            if base > 0 and area > 0:
                height = (2 * area) / base
                print("Altitude =", height)
            else:
                print("Base and area must be positive.")

        elif choice == "8":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                if math.isclose(a, b) and math.isclose(b, c):
                    print("Equilateral Triangle")
                elif math.isclose(a, b) or math.isclose(b, c) or math.isclose(a, c):
                    print("Isosceles Triangle")
                else:
                    print("Scalene Triangle")

                sides = [a, b, c]
                sides.sort()

                if math.isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2):
                    print("It is also a Right-Angled Triangle.")
                elif sides[0] ** 2 + sides[1] ** 2 > sides[2] ** 2:
                    print("It is an Acute-Angled Triangle.")
                else:
                    print("It is an Obtuse-Angled Triangle.")
            else:
                print("Invalid triangle sides.")

        elif choice == "9":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0:
                if a + b > c and a + c > b and b + c > a:
                    print("Triangle Inequality is satisfied.")
                else:
                    print("Triangle Inequality is not satisfied.")
            else:
                print("All sides must be positive.")

        elif choice == "10":
            print("Exiting Triangle Geometry Research Application.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglegeometryresearchapp()