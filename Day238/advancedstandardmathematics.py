import math

def advancedstandardmathematics():

    while True:
        print("\nAdvanced Standard Mathematics :")
        print("1. Find Missing Angle in Triangle")
        print("2. Calculate Triangle Area using Heron's Formula")
        print("3. Check Similar Triangles")
        print("4. Calculate Pythagorean Theorem")
        print("5. Calculate Circle Area and Circumference")
        print("6. Calculate Arc Length")
        print("7. Calculate Sector Area")
        print("8. Calculate Surface Area and Volume of Solids")
        print("9. Calculate Trigonometric Ratios")
        print("10. Calculate Height and Distance")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            angle1 = float(input("Enter first angle: "))
            angle2 = float(input("Enter second angle: "))

            if 0 < angle1 < 180 and 0 < angle2 < 180 and angle1 + angle2 < 180:
                angle3 = 180 - angle1 - angle2
                print("Third Angle:", round(angle3, 2), "degrees")
            else:
                print("Enter valid triangle angles.")

        elif choice == "2":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                s = (a + b + c) / 2
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))
                print("Semi-perimeter:", round(s, 2))
                print("Triangle Area:", round(area, 2))
            else:
                print("Invalid triangle sides.")

        elif choice == "3":
            a1 = float(input("Enter first triangle side 1: "))
            b1 = float(input("Enter first triangle side 2: "))
            a2 = float(input("Enter second triangle side 1: "))
            b2 = float(input("Enter second triangle side 2: "))

            if a1 > 0 and b1 > 0 and a2 > 0 and b2 > 0:
                ratio1 = a1 / a2
                ratio2 = b1 / b2

                print("First Ratio:", round(ratio1, 3))
                print("Second Ratio:", round(ratio2, 3))

                if math.isclose(ratio1, ratio2, rel_tol=1e-5):
                    print("The given side pairs are proportional.")
                    print("Similarity is possible by SAS if the included angles are equal.")
                else:
                    print("The given side pairs are not proportional.")
            else:
                print("Enter positive side lengths.")

        elif choice == "4":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                hypotenuse = math.sqrt(a ** 2 + b ** 2)
                print("Hypotenuse:", round(hypotenuse, 2))
            else:
                print("Sides must be positive.")

        elif choice == "5":
            radius = float(input("Enter circle radius: "))

            if radius > 0:
                area = math.pi * radius ** 2
                circumference = 2 * math.pi * radius
                print("Circle Area:", round(area, 2))
                print("Circumference:", round(circumference, 2))
            else:
                print("Radius must be positive.")

        elif choice == "6":
            radius = float(input("Enter circle radius: "))
            angle = float(input("Enter central angle in degrees: "))

            if radius > 0 and 0 <= angle <= 360:
                arc_length = (angle / 360) * 2 * math.pi * radius
                print("Arc Length:", round(arc_length, 2))
            else:
                print("Enter valid radius and angle.")

        elif choice == "7":
            radius = float(input("Enter circle radius: "))
            angle = float(input("Enter central angle in degrees: "))

            if radius > 0 and 0 <= angle <= 360:
                area = (angle / 360) * math.pi * radius ** 2
                print("Sector Area:", round(area, 2))
            else:
                print("Enter valid radius and angle.")

        elif choice == "8":
            print("\nChoose a Solid")
            print("1. Cube")
            print("2. Cuboid")
            print("3. Cylinder")
            print("4. Cone")
            print("5. Sphere")

            solid = input("Enter your choice: ")

            if solid == "1":
                side = float(input("Enter cube side: "))
                if side > 0:
                    print("Volume:", round(side ** 3, 2))
                    print("Total Surface Area:", round(6 * side ** 2, 2))
                else:
                    print("Side must be positive.")

            elif solid == "2":
                l = float(input("Enter length: "))
                b = float(input("Enter breadth: "))
                h = float(input("Enter height: "))
                if l > 0 and b > 0 and h > 0:
                    print("Volume:", round(l * b * h, 2))
                    print("Total Surface Area:", round(2 * (l*b + b*h + h*l), 2))
                else:
                    print("Dimensions must be positive.")

            elif solid == "3":
                r = float(input("Enter radius: "))
                h = float(input("Enter height: "))
                if r > 0 and h > 0:
                    print("Volume:", round(math.pi * r ** 2 * h, 2))
                    print("Curved Surface Area:", round(2 * math.pi * r * h, 2))
                    print("Total Surface Area:", round(2 * math.pi * r * (r + h), 2))
                else:
                    print("Dimensions must be positive.")

            elif solid == "4":
                r = float(input("Enter radius: "))
                h = float(input("Enter height: "))
                if r > 0 and h > 0:
                    slant = math.sqrt(r ** 2 + h ** 2)
                    print("Slant Height:", round(slant, 2))
                    print("Volume:", round(math.pi * r ** 2 * h / 3, 2))
                    print("Curved Surface Area:", round(math.pi * r * slant, 2))
                    print("Total Surface Area:", round(math.pi * r * (r + slant), 2))
                else:
                    print("Dimensions must be positive.")

            elif solid == "5":
                r = float(input("Enter sphere radius: "))
                if r > 0:
                    print("Volume:", round(4 * math.pi * r ** 3 / 3, 2))
                    print("Surface Area:", round(4 * math.pi * r ** 2, 2))
                else:
                    print("Radius must be positive.")

            else:
                print("Invalid solid choice.")

        elif choice == "9":
            angle = float(input("Enter angle in degrees: "))

            if 0 <= angle <= 360:
                radian = math.radians(angle)
                print("Sine:", round(math.sin(radian), 4))
                print("Cosine:", round(math.cos(radian), 4))

                if not math.isclose(math.cos(radian), 0, abs_tol=1e-10):
                    print("Tangent:", round(math.tan(radian), 4))
                else:
                    print("Tangent: Undefined")

                if not math.isclose(math.sin(radian), 0, abs_tol=1e-10):
                    print("Cosecant:", round(1 / math.sin(radian), 4))
                else:
                    print("Cosecant: Undefined")

                if not math.isclose(math.cos(radian), 0, abs_tol=1e-10):
                    print("Secant:", round(1 / math.cos(radian), 4))
                else:
                    print("Secant: Undefined")
            else:
                print("Enter an angle between 0 and 360 degrees.")

        elif choice == "10":
            distance = float(input("Enter horizontal distance: "))
            angle = float(input("Enter angle of elevation: "))

            if distance > 0 and 0 < angle < 90:
                height = distance * math.tan(math.radians(angle))
                print("Height of Object:", round(height, 2))
            else:
                print("Enter positive distance and angle between 0 and 90.")

        elif choice == "11":
            print("Exiting Advanced Standard Mathematics.")
            break

        else:
            print("Invalid choice. Please try again.")

advancedstandardmathematics()