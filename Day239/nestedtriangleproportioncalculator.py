def nestedtriangleproportioncalculator():
    import math

    while True:
        print("\nNested Triangle Proportion Calculator")
        print("1. Calculate Inner Triangle Side")
        print("2. Calculate Outer Triangle Side")
        print("3. Calculate Scale Factor")
        print("4. Calculate Inner Triangle Area")
        print("5. Calculate Outer Triangle Area")
        print("6. Check Side Proportionality")
        print("7. Calculate Missing Side Using Proportion")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            outer_side = float(input("Enter corresponding outer triangle side: "))
            scale = float(input("Enter inner-to-outer scale factor: "))

            if outer_side > 0 and 0 < scale < 1:
                inner_side = outer_side * scale
                print("Inner Triangle Side:", inner_side)
            else:
                print("Enter positive side length and scale factor between 0 and 1.")

        elif choice == "2":
            inner_side = float(input("Enter corresponding inner triangle side: "))
            scale = float(input("Enter inner-to-outer scale factor: "))

            if inner_side > 0 and 0 < scale < 1:
                outer_side = inner_side / scale
                print("Outer Triangle Side:", outer_side)
            else:
                print("Enter positive side length and scale factor between 0 and 1.")

        elif choice == "3":
            inner_side = float(input("Enter inner triangle side: "))
            outer_side = float(input("Enter corresponding outer triangle side: "))

            if inner_side > 0 and outer_side > 0:
                scale = inner_side / outer_side
                print("Scale Factor:", scale)

                if scale < 1:
                    print("Inner triangle is smaller than outer triangle.")
                elif math.isclose(scale, 1):
                    print("Both corresponding sides are equal.")
                else:
                    print("Inner triangle is larger than outer triangle.")
            else:
                print("Side lengths must be positive.")

        elif choice == "4":
            base = float(input("Enter inner triangle base: "))
            height = float(input("Enter inner triangle height: "))

            if base > 0 and height > 0:
                area = 0.5 * base * height
                print("Inner Triangle Area:", area)
            else:
                print("Base and height must be positive.")

        elif choice == "5":
            base = float(input("Enter outer triangle base: "))
            height = float(input("Enter outer triangle height: "))

            if base > 0 and height > 0:
                area = 0.5 * base * height
                print("Outer Triangle Area:", area)
            else:
                print("Base and height must be positive.")

        elif choice == "6":
            inner1 = float(input("Enter first inner side: "))
            outer1 = float(input("Enter corresponding first outer side: "))
            inner2 = float(input("Enter second inner side: "))
            outer2 = float(input("Enter corresponding second outer side: "))

            if min(inner1, outer1, inner2, outer2) > 0:
                ratio1 = inner1 / outer1
                ratio2 = inner2 / outer2

                print("First Side Ratio:", ratio1)
                print("Second Side Ratio:", ratio2)

                if math.isclose(ratio1, ratio2, rel_tol=1e-9):
                    print("The side ratios are proportional.")
                else:
                    print("The side ratios are not proportional.")
            else:
                print("All side lengths must be positive.")

        elif choice == "7":
            known1 = float(input("Enter first known side: "))
            corresponding1 = float(input("Enter its corresponding side: "))
            known2 = float(input("Enter second known side: "))
            unknown = float(input("Enter corresponding value for unknown side: "))

            if min(known1, corresponding1, known2, unknown) > 0:
                result = corresponding1 * unknown / known1
                print("Missing Proportional Side:", result)
            else:
                print("All values must be positive.")

        elif choice == "N":
            print("Exiting Nested Triangle Proportion Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

nestedtriangleproportioncalculator()