import math

def completetrianglesimilarity():
    print("Complete Triangle Similarity Analyzer")
    print("1. SSS Similarity Test")
    print("2. SAS Similarity Test")
    print("3. AA Similarity Test")
    print("4. Calculate Scale Factor and Missing Sides")
    print("5. Compare Triangle Areas")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        print("Enter corresponding sides of Triangle 1:")
        a1 = float(input("Side 1: "))
        b1 = float(input("Side 2: "))
        c1 = float(input("Side 3: "))

        print("Enter corresponding sides of Triangle 2:")
        a2 = float(input("Side 1: "))
        b2 = float(input("Side 2: "))
        c2 = float(input("Side 3: "))

        if min(a1, b1, c1, a2, b2, c2) <= 0:
            print("All sides must be positive.")
            return

        if a1 + b1 <= c1 or a1 + c1 <= b1 or b1 + c1 <= a1:
            print("Triangle 1 is invalid.")
            return

        if a2 + b2 <= c2 or a2 + c2 <= b2 or b2 + c2 <= a2:
            print("Triangle 2 is invalid.")
            return

        ratios = [a2 / a1, b2 / b1, c2 / c1]

        if math.isclose(ratios[0], ratios[1], rel_tol=1e-6) and math.isclose(ratios[1], ratios[2], rel_tol=1e-6):
            print("Triangles are similar by SSS test.")
            print("Scale Factor =", round(ratios[0], 4))
        else:
            print("Triangles are not similar by SSS test.")

    elif choice == "2":
        a1 = float(input("Enter first side of Triangle 1: "))
        b1 = float(input("Enter second side of Triangle 1: "))
        angle1 = float(input("Enter included angle of Triangle 1: "))

        a2 = float(input("Enter corresponding first side of Triangle 2: "))
        b2 = float(input("Enter corresponding second side of Triangle 2: "))
        angle2 = float(input("Enter included angle of Triangle 2: "))

        if min(a1, b1, a2, b2) <= 0 or not (0 < angle1 < 180 and 0 < angle2 < 180):
            print("Invalid measurements.")
            return

        if (math.isclose(a1 / a2, b1 / b2, rel_tol=1e-6)
                and math.isclose(angle1, angle2, abs_tol=1e-6)):
            print("Triangles are similar by SAS test.")
            print("Scale Factor =", round(a2 / a1, 4))
        else:
            print("Triangles are not similar by SAS test.")

    elif choice == "3":
        angle1 = float(input("Enter first angle of Triangle 1: "))
        angle2 = float(input("Enter second angle of Triangle 1: "))
        angle3 = float(input("Enter first angle of Triangle 2: "))
        angle4 = float(input("Enter second angle of Triangle 2: "))

        if not all(0 < angle < 180 for angle in (angle1, angle2, angle3, angle4)):
            print("Angles must be between 0 and 180 degrees.")
            return

        if angle1 + angle2 >= 180 or angle3 + angle4 >= 180:
            print("Invalid triangle angles.")
            return

        if (math.isclose(angle1, angle3, abs_tol=1e-6)
                and math.isclose(angle2, angle4, abs_tol=1e-6)):
            print("Triangles are similar by AA test.")
        else:
            print("Triangles are not similar by AA test.")

    elif choice == "4":
        known1 = float(input("Enter known side of Triangle 1: "))
        corresponding2 = float(input("Enter corresponding side of Triangle 2: "))
        side1 = float(input("Enter another side of Triangle 1: "))

        if min(known1, corresponding2, side1) <= 0:
            print("All sides must be positive.")
            return

        scale = corresponding2 / known1
        missing = side1 * scale

        print("Scale Factor =", round(scale, 4))
        print("Corresponding Missing Side =", round(missing, 2))

    elif choice == "5":
        area1 = float(input("Enter area of Triangle 1: "))
        scale = float(input("Enter scale factor from Triangle 1 to Triangle 2: "))

        if area1 <= 0 or scale <= 0:
            print("Area and scale factor must be positive.")
            return

        area2 = area1 * scale ** 2
        print("Area of Triangle 2 =", round(area2, 2))
        print("Area Ratio =", "1 :", round(scale ** 2, 4))

    else:
        print("Invalid choice.")

completetrianglesimilarity()