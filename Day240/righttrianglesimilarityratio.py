import math

def righttrianglesimilarityratio():

    while True:
        print("\nRight Triangle Similarity Ratio Calculator ")
        print("1. Calculate similarity ratio")
        print("2. Find missing corresponding side")
        print("3. Calculate scale factor")
        print("4. Calculate area ratio")
        print("5. Verify triangle similarity")
        print("6. Calculate hypotenuse of similar triangle")
        print("7. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                side1 = float(input("Enter corresponding side of first triangle: "))
                side2 = float(input("Enter corresponding side of second triangle: "))

                if side1 <= 0 or side2 <= 0:
                    print("Sides must be positive.")
                    continue

                ratio = side2 / side1
                print("Similarity ratio (first : second) =", round(side1 / side2, 4), ": 1")
                print("Scale factor =", round(ratio, 4))

            elif choice == "2":
                side1 = float(input("Enter side of first triangle: "))
                side2 = float(input("Enter corresponding side of second triangle: "))
                another = float(input("Enter another side of first triangle: "))

                if min(side1, side2, another) <= 0:
                    print("Sides must be positive.")
                    continue

                missing = another * side2 / side1
                print("Missing corresponding side =", round(missing, 4))

            elif choice == "3":
                original = float(input("Enter original side length: "))
                enlarged = float(input("Enter scaled side length: "))

                if original <= 0 or enlarged <= 0:
                    print("Sides must be positive.")
                    continue

                scale = enlarged / original
                print("Scale factor =", round(scale, 4))

                if scale > 1:
                    print("Triangle is enlarged.")
                elif scale < 1:
                    print("Triangle is reduced.")
                else:
                    print("Both triangles have the same size.")

            elif choice == "4":
                side1 = float(input("Enter corresponding side of first triangle: "))
                side2 = float(input("Enter corresponding side of second triangle: "))

                if side1 <= 0 or side2 <= 0:
                    print("Sides must be positive.")
                    continue

                area_ratio = (side2 / side1) ** 2
                print("Area of second / Area of first =", round(area_ratio, 4))

            elif choice == "5":
                a1 = float(input("Enter first leg of triangle 1: "))
                b1 = float(input("Enter second leg of triangle 1: "))
                a2 = float(input("Enter corresponding first leg of triangle 2: "))
                b2 = float(input("Enter corresponding second leg of triangle 2: "))

                if min(a1, b1, a2, b2) <= 0:
                    print("Sides must be positive.")
                    continue

                ratio1 = a2 / a1
                ratio2 = b2 / b1

                if math.isclose(ratio1, ratio2, rel_tol=0.0001):
                    print("The right triangles are similar.")
                    print("Scale factor =", round(ratio1, 4))
                else:
                    print("The right triangles are not similar.")

            elif choice == "6":
                a = float(input("Enter first leg of original triangle: "))
                b = float(input("Enter second leg of original triangle: "))
                scale = float(input("Enter scale factor: "))

                if min(a, b, scale) <= 0:
                    print("All values must be positive.")
                    continue

                hypotenuse = math.sqrt(a ** 2 + b ** 2)
                print("Original hypotenuse =", round(hypotenuse, 4))
                print("Similar triangle hypotenuse =", round(hypotenuse * scale, 4))

            elif choice == "7":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

righttrianglesimilarityratio()