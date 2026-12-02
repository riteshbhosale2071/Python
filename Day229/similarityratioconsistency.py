def similarityratioconsistency():
    print("Similarity Ratio Consistency Detector :")

    while True:
        print("\n1. Check three corresponding side ratios")
        print("2. Check two triangle side proportions")
        print("3. Calculate missing corresponding side")
        print("4. Check perimeter ratio consistency")
        print("5. Check area ratio consistency")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nEnter corresponding sides of Triangle 1:")
            a1 = float(input("Side 1: "))
            b1 = float(input("Side 2: "))
            c1 = float(input("Side 3: "))

            print("\nEnter corresponding sides of Triangle 2:")
            a2 = float(input("Side 1: "))
            b2 = float(input("Side 2: "))
            c2 = float(input("Side 3: "))

            if min(a1, b1, c1, a2, b2, c2) <= 0:
                print("All side lengths must be positive.")
            else:
                r1 = a2 / a1
                r2 = b2 / b1
                r3 = c2 / c1

                print("Ratio 1:", round(r1, 4))
                print("Ratio 2:", round(r2, 4))
                print("Ratio 3:", round(r3, 4))

                if max(r1, r2, r3) - min(r1, r2, r3) < 0.000001:
                    print("Ratios are consistent. Triangles are similar by SSS.")
                else:
                    print("Ratios are inconsistent. Triangles are not similar by SSS.")

        elif choice == "2":
            a = float(input("Enter first side of Triangle 1: "))
            b = float(input("Enter corresponding side of Triangle 2: "))
            c = float(input("Enter another side of Triangle 1: "))
            d = float(input("Enter corresponding side of Triangle 2: "))

            if min(a, b, c, d) <= 0:
                print("All side lengths must be positive.")
            else:
                r1 = b / a
                r2 = d / c

                print("First ratio:", round(r1, 4))
                print("Second ratio:", round(r2, 4))

                if abs(r1 - r2) < 0.000001:
                    print("The side proportions are consistent.")
                else:
                    print("The side proportions are not consistent.")

        elif choice == "3":
            known1 = float(input("Enter known side of Triangle 1: "))
            known2 = float(input("Enter corresponding side of Triangle 2: "))
            target = float(input("Enter another side of Triangle 1: "))

            if min(known1, known2, target) <= 0:
                print("All side lengths must be positive.")
            else:
                scale = known2 / known1
                missing = target * scale

                print("Scale factor:", round(scale, 4))
                print("Missing corresponding side:", round(missing, 4))

        elif choice == "4":
            p1 = float(input("Enter perimeter of Triangle 1: "))
            p2 = float(input("Enter perimeter of Triangle 2: "))
            s1 = float(input("Enter a side of Triangle 1: "))
            s2 = float(input("Enter its corresponding side of Triangle 2: "))

            if min(p1, p2, s1, s2) <= 0:
                print("All values must be positive.")
            else:
                perimeter_ratio = p2 / p1
                side_ratio = s2 / s1

                print("Perimeter ratio:", round(perimeter_ratio, 4))
                print("Side ratio:", round(side_ratio, 4))

                if abs(perimeter_ratio - side_ratio) < 0.000001:
                    print("Perimeter and side ratios are consistent.")
                else:
                    print("Perimeter and side ratios are inconsistent.")

        elif choice == "5":
            area1 = float(input("Enter area of Triangle 1: "))
            area2 = float(input("Enter area of Triangle 2: "))
            side1 = float(input("Enter corresponding side of Triangle 1: "))
            side2 = float(input("Enter corresponding side of Triangle 2: "))

            if min(area1, area2, side1, side2) <= 0:
                print("All values must be positive.")
            else:
                area_ratio = area2 / area1
                side_ratio_squared = (side2 / side1) ** 2

                print("Area ratio:", round(area_ratio, 4))
                print("Square of side ratio:", round(side_ratio_squared, 4))

                if abs(area_ratio - side_ratio_squared) < 0.000001:
                    print("Area and side ratios are consistent.")
                else:
                    print("Area and side ratios are inconsistent.")

        elif choice == "6":
            print("Exiting Similarity Ratio Consistency Detector.")
            break

        else:
            print("Invalid choice. Please try again.")

similarityratioconsistency()