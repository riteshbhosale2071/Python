import math

def similartrianglesidedifference():

    while True:
        print("\nSimilar Triangle Side Difference Calculator")
        print("1. Calculate Difference Between Corresponding Sides")
        print("2. Calculate Missing Side Using Similarity")
        print("3. Calculate Scale Factor")
        print("4. Compare Perimeters of Similar Triangles")
        print("5. Calculate Difference Between Perimeters")
        print("6. Calculate Area Ratio")
        print("7. Calculate Difference Between Corresponding Areas")
        print("8. Verify Similarity Using Three Sides")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            side1 = float(input("Enter first triangle side: "))
            side2 = float(input("Enter corresponding second triangle side: "))

            if side1 > 0 and side2 > 0:
                difference = abs(side1 - side2)
                print("Side Difference:", round(difference, 2))
            else:
                print("Side lengths must be positive.")

        elif choice == "2":
            known1 = float(input("Enter known side of first triangle: "))
            corresponding = float(input("Enter corresponding side of second triangle: "))
            target = float(input("Enter another side of first triangle: "))

            if known1 > 0 and corresponding > 0 and target > 0:
                scale = corresponding / known1
                missing = target * scale

                print("Scale Factor:", round(scale, 3))
                print("Corresponding Missing Side:", round(missing, 2))
            else:
                print("All side lengths must be positive.")

        elif choice == "3":
            side1 = float(input("Enter side of first triangle: "))
            side2 = float(input("Enter corresponding side of second triangle: "))

            if side1 > 0 and side2 > 0:
                scale = side2 / side1
                print("Scale Factor from Triangle 1 to Triangle 2:", round(scale, 3))

                if scale > 1:
                    print("Second triangle is enlarged.")
                elif scale < 1:
                    print("Second triangle is reduced.")
                else:
                    print("Both corresponding sides are equal.")
            else:
                print("Side lengths must be positive.")

        elif choice == "4":
            p1 = float(input("Enter perimeter of first triangle: "))
            p2 = float(input("Enter perimeter of second triangle: "))

            if p1 > 0 and p2 > 0:
                ratio = p2 / p1
                print("Perimeter Ratio:", round(ratio, 3))

                if math.isclose(ratio, 1, rel_tol=1e-5):
                    print("Both perimeters are equal.")
                else:
                    print("Perimeters are proportional by the scale factor.")
            else:
                print("Perimeters must be positive.")

        elif choice == "5":
            p1 = float(input("Enter first triangle perimeter: "))
            p2 = float(input("Enter second triangle perimeter: "))

            if p1 > 0 and p2 > 0:
                difference = abs(p1 - p2)
                print("Difference Between Perimeters:", round(difference, 2))
            else:
                print("Perimeters must be positive.")

        elif choice == "6":
            scale = float(input("Enter side scale factor from first to second triangle: "))

            if scale > 0:
                area_ratio = scale ** 2
                print("Side Scale Factor:", round(scale, 3))
                print("Area Ratio (Triangle 2 / Triangle 1):", round(area_ratio, 3))
            else:
                print("Scale factor must be positive.")

        elif choice == "7":
            area1 = float(input("Enter area of first triangle: "))
            area2 = float(input("Enter area of second triangle: "))

            if area1 > 0 and area2 > 0:
                difference = abs(area1 - area2)
                print("Difference Between Areas:", round(difference, 2))
                print("Area Ratio:", round(area2 / area1, 3))
            else:
                print("Areas must be positive.")

        elif choice == "8":
            print("Enter corresponding sides of both triangles.")

            a1 = float(input("Triangle 1 side 1: "))
            b1 = float(input("Triangle 1 side 2: "))
            c1 = float(input("Triangle 1 side 3: "))

            a2 = float(input("Triangle 2 side 1: "))
            b2 = float(input("Triangle 2 side 2: "))
            c2 = float(input("Triangle 2 side 3: "))

            if min(a1, b1, c1, a2, b2, c2) > 0:
                if (a1 + b1 > c1 and a1 + c1 > b1 and b1 + c1 > a1 and
                    a2 + b2 > c2 and a2 + c2 > b2 and b2 + c2 > a2):

                    r1 = a2 / a1
                    r2 = b2 / b1
                    r3 = c2 / c1

                    print("Side Ratio 1:", round(r1, 3))
                    print("Side Ratio 2:", round(r2, 3))
                    print("Side Ratio 3:", round(r3, 3))

                    if (math.isclose(r1, r2, rel_tol=1e-5) and
                        math.isclose(r2, r3, rel_tol=1e-5)):
                        print("The triangles are similar by SSS.")
                    else:
                        print("The triangles are not similar by SSS.")
                else:
                    print("The given measurements do not form valid triangles.")
            else:
                print("All side lengths must be positive.")

        elif choice == "9":
            print("Exiting Similar Triangle Side Difference Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

similartrianglesidedifference()