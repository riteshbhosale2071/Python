import math

def automatedsimilarityproofassistant():

    while True:
        print("\nAutomated Similarity Proof Assistant")
        print("1. Verify AA Similarity")
        print("2. Verify SAS Similarity")
        print("3. Verify SSS Similarity")
        print("4. Find Missing Corresponding Side")
        print("5. Calculate Similarity Scale Factor")
        print("6. Find Missing Side Using Scale Factor")
        print("7. Compare Areas of Similar Triangles")
        print("8. Verify Triangle Similarity Using Coordinates")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            angle1 = float(input("Enter first angle of triangle 1: "))
            angle2 = float(input("Enter second angle of triangle 1: "))
            angle3 = float(input("Enter first angle of triangle 2: "))
            angle4 = float(input("Enter second angle of triangle 2: "))

            if all(0 < x < 180 for x in [angle1, angle2, angle3, angle4]):
                if math.isclose(angle1, angle3) and math.isclose(angle2, angle4):
                    print("Triangles are similar by AA criterion.")
                else:
                    print("Triangles are not similar by AA criterion.")
            else:
                print("Angles must be between 0 and 180 degrees.")

        elif choice == "2":
            a1 = float(input("Enter first side of triangle 1: "))
            b1 = float(input("Enter second side of triangle 1: "))
            angle1 = float(input("Enter included angle of triangle 1: "))

            a2 = float(input("Enter corresponding first side of triangle 2: "))
            b2 = float(input("Enter corresponding second side of triangle 2: "))
            angle2 = float(input("Enter included angle of triangle 2: "))

            if min(a1, b1, a2, b2) > 0 and 0 < angle1 < 180 and 0 < angle2 < 180:
                if (math.isclose(a1 / a2, b1 / b2)
                        and math.isclose(angle1, angle2)):
                    print("Triangles are similar by SAS criterion.")
                else:
                    print("Triangles are not similar by SAS criterion.")
            else:
                print("Enter valid positive sides and angles.")

        elif choice == "3":
            a1 = float(input("Enter first side of triangle 1: "))
            b1 = float(input("Enter second side of triangle 1: "))
            c1 = float(input("Enter third side of triangle 1: "))

            a2 = float(input("Enter corresponding first side of triangle 2: "))
            b2 = float(input("Enter corresponding second side of triangle 2: "))
            c2 = float(input("Enter corresponding third side of triangle 2: "))

            sides1 = [a1, b1, c1]
            sides2 = [a2, b2, c2]

            if min(sides1 + sides2) > 0:
                if (math.isclose(a1 / a2, b1 / b2)
                        and math.isclose(b1 / b2, c1 / c2)):
                    print("Triangles are similar by SSS criterion.")
                else:
                    print("Triangles are not similar by SSS criterion.")
            else:
                print("All side lengths must be positive.")

        elif choice == "4":
            known1 = float(input("Enter known side of triangle 1: "))
            corresponding1 = float(input("Enter corresponding side of triangle 2: "))
            known2 = float(input("Enter another side of triangle 1: "))
            missing = float(input("Enter corresponding side of triangle 2 (0 if unknown): "))

            if known1 > 0 and corresponding1 > 0 and known2 > 0 and missing == 0:
                result = (known2 * corresponding1) / known1
                print("Missing Corresponding Side =", result)
            else:
                print("Enter valid values and use 0 for the unknown side.")

        elif choice == "5":
            side1 = float(input("Enter side of first triangle: "))
            side2 = float(input("Enter corresponding side of second triangle: "))

            if side1 > 0 and side2 > 0:
                scale = side2 / side1
                print("Similarity Scale Factor =", scale)
            else:
                print("Side lengths must be positive.")

        elif choice == "6":
            side = float(input("Enter known side length: "))
            scale = float(input("Enter similarity scale factor: "))

            if side > 0 and scale > 0:
                missing = side * scale
                print("Corresponding Side Length =", missing)
            else:
                print("Side length and scale factor must be positive.")

        elif choice == "7":
            area1 = float(input("Enter area of first triangle: "))
            scale = float(input("Enter similarity scale factor: "))

            if area1 > 0 and scale > 0:
                area2 = area1 * scale ** 2
                print("Area of Second Triangle =", area2)
                print("Area Ratio =", 1, ":", scale ** 2)
            else:
                print("Area and scale factor must be positive.")

        elif choice == "8":
            print("Enter coordinates of triangle 1:")
            x1 = float(input("A x-coordinate: "))
            y1 = float(input("A y-coordinate: "))
            x2 = float(input("B x-coordinate: "))
            y2 = float(input("B y-coordinate: "))
            x3 = float(input("C x-coordinate: "))
            y3 = float(input("C y-coordinate: "))

            print("Enter coordinates of triangle 2:")
            x4 = float(input("D x-coordinate: "))
            y4 = float(input("D y-coordinate: "))
            x5 = float(input("E x-coordinate: "))
            y5 = float(input("E y-coordinate: "))
            x6 = float(input("F x-coordinate: "))
            y6 = float(input("F y-coordinate: "))

            def sides(xa, ya, xb, yb, xc, yc):
                return sorted([
                    math.hypot(xb - xa, yb - ya),
                    math.hypot(xc - xb, yc - yb),
                    math.hypot(xa - xc, ya - yc)
                ])

            s1 = sides(x1, y1, x2, y2, x3, y3)
            s2 = sides(x4, y4, x5, y5, x6, y6)

            if s1[0] > 0 and s2[0] > 0:
                if (math.isclose(s1[0] / s2[0], s1[1] / s2[1])
                        and math.isclose(s1[1] / s2[1], s1[2] / s2[2])):
                    print("Triangles are similar by SSS criterion.")
                else:
                    print("Triangles are not similar.")
            else:
                print("One or both triangles are degenerate.")

        elif choice == "9":
            print("Exiting Automated Similarity Proof Assistant.")
            break

        else:
            print("Invalid choice. Please try again.")

automatedsimilarityproofassistant()