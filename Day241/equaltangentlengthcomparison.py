import math

def equaltangentlengthcomparison():

    while True:
        print("\nEqual Tangent Length Comparison")
        print("1. Calculate Tangent Length from External Point")
        print("2. Compare Two Tangent Lengths")
        print("3. Find Missing Tangent Length")
        print("4. Find Circle Radius")
        print("5. Find Distance from Centre")
        print("6. Compare Tangents Using Coordinates")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter circle radius: "))
            distance = float(input("Enter distance from centre to external point: "))

            if radius > 0 and distance > radius:
                tangent = math.sqrt(distance ** 2 - radius ** 2)

                print("First Tangent Length:", round(tangent, 2))
                print("Second Tangent Length:", round(tangent, 2))
                print("Result: Both tangent lengths are equal.")
            else:
                print("Radius must be positive and distance must exceed radius.")

        elif choice == "2":
            pa = float(input("Enter first tangent length PA: "))
            pb = float(input("Enter second tangent length PB: "))

            if pa > 0 and pb > 0:
                difference = abs(pa - pb)

                print("Length Difference:", round(difference, 4))

                if math.isclose(pa, pb, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Tangent lengths are equal within tolerance.")
                else:
                    print("Result: Tangent lengths are not equal.")
            else:
                print("Tangent lengths must be positive.")

        elif choice == "3":
            pa = float(input("Enter tangent length PA: "))

            if pa > 0:
                pb = pa

                print("Missing Tangent Length PB:", round(pb, 2))
            else:
                print("Tangent length must be positive.")

        elif choice == "4":
            distance = float(input("Enter distance from centre to external point: "))
            tangent = float(input("Enter tangent length: "))

            if distance > 0 and 0 < tangent < distance:
                radius = math.sqrt(distance ** 2 - tangent ** 2)

                print("Circle Radius:", round(radius, 2))
            else:
                print("Tangent length must be positive and less than the distance.")

        elif choice == "5":
            radius = float(input("Enter circle radius: "))
            tangent = float(input("Enter tangent length: "))

            if radius > 0 and tangent > 0:
                distance = math.hypot(radius, tangent)

                print("Distance from Centre to External Point:", round(distance, 2))
            else:
                print("Enter positive values.")

        elif choice == "6":
            print("Enter coordinates of external point P and tangent points A and B.")

            px = float(input("Enter P X-coordinate: "))
            py = float(input("Enter P Y-coordinate: "))
            ax = float(input("Enter A X-coordinate: "))
            ay = float(input("Enter A Y-coordinate: "))
            bx = float(input("Enter B X-coordinate: "))
            by = float(input("Enter B Y-coordinate: "))

            pa = math.hypot(ax - px, ay - py)
            pb = math.hypot(bx - px, by - py)

            if pa > 0 and pb > 0 and (ax != bx or ay != by):
                print("Length PA:", round(pa, 2))
                print("Length PB:", round(pb, 2))

                if math.isclose(pa, pb, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Segment lengths are equal within tolerance.")
                else:
                    print("Result: Segment lengths are not equal.")
            else:
                print("Enter two distinct endpoints, neither equal to P.")

        elif choice == "7":
            print("Exiting Equal Tangent Length Comparison.")
            break

        else:
            print("Invalid choice. Please try again.")

equaltangentlengthcomparison()