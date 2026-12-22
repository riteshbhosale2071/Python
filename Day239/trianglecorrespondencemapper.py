import math

def trianglecorrespondencemapper():

    while True:
        print("\nTriangle Correspondence Mapper")
        print("1. Map Corresponding Vertices")
        print("2. Map Corresponding Sides")
        print("3. Map Corresponding Angles")
        print("4. Check Side Correspondence")
        print("5. Calculate Corresponding Side Ratios")
        print("6. Check Triangle Similarity")
        print("7. Calculate Scale Factor")
        print("8. Display Complete Triangle Correspondence")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            vertices1 = input("Enter first triangle vertices (e.g. ABC): ").upper()
            vertices2 = input("Enter second triangle vertices (e.g. PQR): ").upper()

            if len(vertices1) == 3 and len(vertices2) == 3 and len(set(vertices1)) == 3 and len(set(vertices2)) == 3:
                print("Corresponding Vertices:")
                for i in range(3):
                    print(vertices1[i], "<---->", vertices2[i])
            else:
                print("Enter three distinct vertices for each triangle.")

        elif choice == "2":
            vertices1 = input("Enter first triangle vertices: ").upper()
            vertices2 = input("Enter second triangle vertices: ").upper()

            if len(vertices1) == 3 and len(vertices2) == 3 and len(set(vertices1)) == 3 and len(set(vertices2)) == 3:
                print("Corresponding Sides:")
                print(vertices1[0] + vertices1[1], "<---->", vertices2[0] + vertices2[1])
                print(vertices1[1] + vertices1[2], "<---->", vertices2[1] + vertices2[2])
                print(vertices1[2] + vertices1[0], "<---->", vertices2[2] + vertices2[0])
            else:
                print("Enter three distinct vertices for each triangle.")

        elif choice == "3":
            vertices1 = input("Enter first triangle vertices: ").upper()
            vertices2 = input("Enter second triangle vertices: ").upper()

            if len(vertices1) == 3 and len(vertices2) == 3 and len(set(vertices1)) == 3 and len(set(vertices2)) == 3:
                print("Corresponding Angles:")
                for i in range(3):
                    print("Angle", vertices1[i], "<---->", "Angle", vertices2[i])
            else:
                print("Enter three distinct vertices for each triangle.")

        elif choice == "4":
            a1 = float(input("Enter first corresponding side of triangle 1: "))
            a2 = float(input("Enter first corresponding side of triangle 2: "))
            b1 = float(input("Enter second corresponding side of triangle 1: "))
            b2 = float(input("Enter second corresponding side of triangle 2: "))

            if a1 > 0 and a2 > 0 and b1 > 0 and b2 > 0:
                ratio1 = a1 / a2
                ratio2 = b1 / b2

                print("First Side Ratio:", round(ratio1, 3))
                print("Second Side Ratio:", round(ratio2, 3))

                if math.isclose(ratio1, ratio2, rel_tol=1e-5):
                    print("Side Correspondence is Proportional.")
                else:
                    print("Side Correspondence is Not Proportional.")
            else:
                print("All side lengths must be positive.")

        elif choice == "5":
            print("Enter corresponding side lengths.")
            side1 = float(input("Enter side length of first triangle: "))
            side2 = float(input("Enter corresponding side length of second triangle: "))

            if side1 > 0 and side2 > 0:
                ratio = side2 / side1
                print("Scale Factor from Triangle 1 to Triangle 2:", round(ratio, 3))
            else:
                print("Side lengths must be positive.")

        elif choice == "6":
            print("Enter all three pairs of corresponding sides.")
            a1 = float(input("Triangle 1 side AB: "))
            b1 = float(input("Triangle 1 side BC: "))
            c1 = float(input("Triangle 1 side CA: "))

            a2 = float(input("Triangle 2 side PQ: "))
            b2 = float(input("Triangle 2 side QR: "))
            c2 = float(input("Triangle 2 side RP: "))

            if min(a1, b1, c1, a2, b2, c2) > 0:
                if (a1 + b1 > c1 and a1 + c1 > b1 and b1 + c1 > a1 and
                    a2 + b2 > c2 and a2 + c2 > b2 and b2 + c2 > a2):

                    ratio1 = a1 / a2
                    ratio2 = b1 / b2
                    ratio3 = c1 / c2

                    print("AB/PQ:", round(ratio1, 3))
                    print("BC/QR:", round(ratio2, 3))
                    print("CA/RP:", round(ratio3, 3))

                    if (math.isclose(ratio1, ratio2, rel_tol=1e-5) and
                        math.isclose(ratio2, ratio3, rel_tol=1e-5)):
                        print("Triangles are Similar by SSS.")
                    else:
                        print("Triangles are Not Similar by SSS.")
                else:
                    print("The given side lengths do not form valid triangles.")
            else:
                print("All side lengths must be positive.")

        elif choice == "7":
            original = float(input("Enter original side length: "))
            corresponding = float(input("Enter corresponding new side length: "))

            if original > 0 and corresponding > 0:
                scale = corresponding / original
                print("Scale Factor:", round(scale, 3))

                if scale > 1:
                    print("The second triangle is enlarged.")
                elif scale < 1:
                    print("The second triangle is reduced.")
                else:
                    print("Both corresponding sides are equal.")
            else:
                print("Side lengths must be positive.")

        elif choice == "8":
            first = input("Enter first triangle vertices (e.g. ABC): ").upper()
            second = input("Enter second triangle vertices (e.g. PQR): ").upper()

            if len(first) == 3 and len(second) == 3 and len(set(first)) == 3 and len(set(second)) == 3:
                print("\nComplete Correspondence Map")
                print("Triangle", first, "<---->", "Triangle", second)

                for i in range(3):
                    print("Vertex:", first[i], "<---->", second[i])

                print("Side:", first[0] + first[1], "<---->", second[0] + second[1])
                print("Side:", first[1] + first[2], "<---->", second[1] + second[2])
                print("Side:", first[2] + first[0], "<---->", second[2] + second[0])

                print("Angle:", first[0], "<---->", second[0])
                print("Angle:", first[1], "<---->", second[1])
                print("Angle:", first[2], "<---->", second[2])
            else:
                print("Enter three distinct vertices for each triangle.")

        elif choice == "9":
            print("Exiting Triangle Correspondence Mapper.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglecorrespondencemapper()