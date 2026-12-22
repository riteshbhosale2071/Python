import math

def trianglesideratioreduction():

    while True:
        print("\nTriangle Side Ratio Reduction Program")
        print("1. Reduce a Two-Side Ratio")
        print("2. Reduce a Three-Side Ratio")
        print("3. Find Missing Side Using Ratio")
        print("4. Compare Two Triangle Side Ratios")
        print("5. Check Whether Two Triangles Have Proportional Sides")
        print("6. Find Scale Factor Between Two Triangles")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            a = int(input("Enter first side: "))
            b = int(input("Enter second side: "))

            if a > 0 and b > 0:
                divisor = math.gcd(a, b)
                print("Reduced Ratio:", a // divisor, ":", b // divisor)
            else:
                print("Side lengths must be positive integers.")

        elif choice == "2":
            a = int(input("Enter first side: "))
            b = int(input("Enter second side: "))
            c = int(input("Enter third side: "))

            if a > 0 and b > 0 and c > 0:
                if a + b > c and a + c > b and b + c > a:
                    divisor = math.gcd(math.gcd(a, b), c)
                    print("Reduced Ratio:",
                          a // divisor, ":",
                          b // divisor, ":",
                          c // divisor)
                else:
                    print("These sides cannot form a triangle.")
            else:
                print("Side lengths must be positive integers.")

        elif choice == "3":
            known_side = float(input("Enter known side length: "))
            known_ratio = float(input("Enter its ratio value: "))
            required_ratio = float(input("Enter required ratio value: "))

            if known_side > 0 and known_ratio > 0 and required_ratio > 0:
                missing_side = known_side * required_ratio / known_ratio
                print("Missing Side Length:", missing_side)
            else:
                print("All values must be positive.")

        elif choice == "4":
            a = float(input("Enter first ratio value of triangle 1: "))
            b = float(input("Enter second ratio value of triangle 1: "))
            c = float(input("Enter first ratio value of triangle 2: "))
            d = float(input("Enter second ratio value of triangle 2: "))

            if a > 0 and b > 0 and c > 0 and d > 0:
                ratio1 = a / b
                ratio2 = c / d

                print("First Ratio:", ratio1)
                print("Second Ratio:", ratio2)

                if math.isclose(ratio1, ratio2, rel_tol=1e-9):
                    print("Both ratios are equivalent.")
                else:
                    print("Both ratios are different.")
            else:
                print("All ratio values must be positive.")

        elif choice == "5":
            a1 = float(input("Enter first side of triangle 1: "))
            b1 = float(input("Enter second side of triangle 1: "))
            c1 = float(input("Enter third side of triangle 1: "))

            a2 = float(input("Enter first side of triangle 2: "))
            b2 = float(input("Enter second side of triangle 2: "))
            c2 = float(input("Enter third side of triangle 2: "))

            if min(a1, b1, c1, a2, b2, c2) > 0:
                valid1 = a1 + b1 > c1 and a1 + c1 > b1 and b1 + c1 > a1
                valid2 = a2 + b2 > c2 and a2 + c2 > b2 and b2 + c2 > a2

                if valid1 and valid2:
                    r1 = a2 / a1
                    r2 = b2 / b1
                    r3 = c2 / c1

                    if (math.isclose(r1, r2, rel_tol=1e-9)
                            and math.isclose(r2, r3, rel_tol=1e-9)):
                        print("All corresponding sides are proportional.")
                        print("Triangles are similar by SSS.")
                    else:
                        print("Corresponding sides are not proportional.")
                else:
                    print("One or both sets of sides cannot form triangles.")
            else:
                print("All side lengths must be positive.")

        elif choice == "6":
            original_side = float(input("Enter original triangle side: "))
            new_side = float(input("Enter corresponding new triangle side: "))

            if original_side > 0 and new_side > 0:
                scale_factor = new_side / original_side
                print("Scale Factor:", scale_factor)

                if scale_factor > 1:
                    print("The new triangle is enlarged.")
                elif scale_factor < 1:
                    print("The new triangle is reduced.")
                else:
                    print("Both corresponding sides are equal.")
            else:
                print("Side lengths must be positive.")

        elif choice == "N":
            print("Exiting Triangle Side Ratio Reduction Program.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglesideratioreduction()