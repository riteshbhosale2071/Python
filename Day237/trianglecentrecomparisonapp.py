import math

def trianglecentrecomparisonapp():

    while True:
        print("\nTriangle Centre Comparison Application")
        print("1. Calculate Centroid")
        print("2. Calculate Incentre")
        print("3. Calculate Circumcentre")
        print("4. Calculate Orthocentre")
        print("5. Compare Centroid and Incentre")
        print("6. Compare Centroid and Circumcentre")
        print("7. Compare All Triangle Centres")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "6", "7"]:
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            area2 = abs(
                (x2 - x1) * (y3 - y1) -
                (x3 - x1) * (y2 - y1)
            )

            if math.isclose(area2, 0, abs_tol=1e-10):
                print("Invalid triangle. Points are collinear.")
                continue

            centroid_x = (x1 + x2 + x3) / 3
            centroid_y = (y1 + y2 + y3) / 3

            a = math.hypot(x3 - x2, y3 - y2)
            b = math.hypot(x1 - x3, y1 - y3)
            c = math.hypot(x2 - x1, y2 - y1)

            perimeter = a + b + c

            incentre_x = (a * x1 + b * x2 + c * x3) / perimeter
            incentre_y = (a * y1 + b * y2 + c * y3) / perimeter

            d = 2 * (
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            )

            ux = (
                (x1 ** 2 + y1 ** 2) * (y2 - y3) +
                (x2 ** 2 + y2 ** 2) * (y3 - y1) +
                (x3 ** 2 + y3 ** 2) * (y1 - y2)
            ) / d

            uy = (
                (x1 ** 2 + y1 ** 2) * (x3 - x2) +
                (x2 ** 2 + y2 ** 2) * (x1 - x3) +
                (x3 ** 2 + y3 ** 2) * (x2 - x1)
            ) / d

            circumcentre_x = ux
            circumcentre_y = uy

            # Calculate orthocentre using H = A + B + C - 2O
            orthocentre_x = x1 + x2 + x3 - 2 * ux
            orthocentre_y = y1 + y2 + y3 - 2 * uy

            if choice == "1":
                print("Centroid =", (centroid_x, centroid_y))

            elif choice == "2":
                print("Incentre =", (incentre_x, incentre_y))

            elif choice == "3":
                print("Circumcentre =", (circumcentre_x, circumcentre_y))

            elif choice == "4":
                print("Orthocentre =", (orthocentre_x, orthocentre_y))

            elif choice == "5":
                print("Centroid =", (centroid_x, centroid_y))
                print("Incentre =", (incentre_x, incentre_y))
                distance = math.hypot(
                    centroid_x - incentre_x,
                    centroid_y - incentre_y
                )
                print("Distance between centres =", distance)

            elif choice == "6":
                print("Centroid =", (centroid_x, centroid_y))
                print("Circumcentre =", (circumcentre_x, circumcentre_y))
                distance = math.hypot(
                    centroid_x - circumcentre_x,
                    centroid_y - circumcentre_y
                )
                print("Distance between centres =", distance)

            elif choice == "7":
                print("Centroid =", (centroid_x, centroid_y))
                print("Incentre =", (incentre_x, incentre_y))
                print("Circumcentre =", (circumcentre_x, circumcentre_y))
                print("Orthocentre =", (orthocentre_x, orthocentre_y))

        elif choice == "8":
            print("Exiting Triangle Centre Comparison Application.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglecentrecomparisonapp()