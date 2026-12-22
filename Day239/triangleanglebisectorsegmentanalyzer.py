import math

def triangleanglebisectorsegmentanalyzer():

    while True:
        print("\nTriangle Angle Bisector Segment Analyzer")
        print("1. Calculate First Divided Segment")
        print("2. Calculate Second Divided Segment")
        print("3. Calculate Angle Bisector Ratio")
        print("4. Verify Angle Bisector Theorem")
        print("5. Calculate Unknown Opposite Side")
        print("6. Calculate Angle Bisector Length")
        print("7. Compare Divided Segments")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            side1 = float(input("Enter first adjacent side: "))
            side2 = float(input("Enter second adjacent side: "))
            total = float(input("Enter total opposite side: "))

            if side1 > 0 and side2 > 0 and total > 0:
                segment1 = total * side1 / (side1 + side2)
                print("First Segment Length:", segment1)
            else:
                print("All values must be positive.")

        elif choice == "2":
            side1 = float(input("Enter first adjacent side: "))
            side2 = float(input("Enter second adjacent side: "))
            total = float(input("Enter total opposite side: "))

            if side1 > 0 and side2 > 0 and total > 0:
                segment2 = total * side2 / (side1 + side2)
                print("Second Segment Length:", segment2)
            else:
                print("All values must be positive.")

        elif choice == "3":
            side1 = float(input("Enter first adjacent side: "))
            side2 = float(input("Enter second adjacent side: "))

            if side1 > 0 and side2 > 0:
                ratio = side1 / side2
                print("Angle Bisector Segment Ratio:", ratio)
                print("Reduced Ratio:", side1, ":", side2)
            else:
                print("Side lengths must be positive.")

        elif choice == "4":
            side1 = float(input("Enter first adjacent side: "))
            side2 = float(input("Enter second adjacent side: "))
            segment1 = float(input("Enter first divided segment: "))
            segment2 = float(input("Enter second divided segment: "))

            if min(side1, side2, segment1, segment2) > 0:
                ratio1 = side1 / side2
                ratio2 = segment1 / segment2

                print("Adjacent Side Ratio:", ratio1)
                print("Divided Segment Ratio:", ratio2)

                if math.isclose(ratio1, ratio2, rel_tol=1e-9):
                    print("Angle Bisector Theorem is verified.")
                else:
                    print("Angle Bisector Theorem is not verified.")
            else:
                print("All values must be positive.")

        elif choice == "5":
            side1 = float(input("Enter first adjacent side: "))
            side2 = float(input("Enter second adjacent side: "))
            segment1 = float(input("Enter first divided segment: "))
            segment2 = float(input("Enter second divided segment: "))

            if min(side1, side2, segment1, segment2) > 0:
                total = segment1 + segment2
                print("Unknown Opposite Side Length:", total)
            else:
                print("All values must be positive.")

        elif choice == "6":
            a = float(input("Enter first adjacent side: "))
            b = float(input("Enter second adjacent side: "))
            c = float(input("Enter opposite side length: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
                length = math.sqrt(a * b * ((a + b) ** 2 - c ** 2)) / (a + b)
                print("Angle Bisector Length:", length)
            else:
                print("Invalid triangle side lengths.")

        elif choice == "7":
            segment1 = float(input("Enter first divided segment: "))
            segment2 = float(input("Enter second divided segment: "))

            if segment1 > 0 and segment2 > 0:
                difference = abs(segment1 - segment2)
                print("Segment Difference:", difference)

                if math.isclose(segment1, segment2, rel_tol=1e-9):
                    print("Both segments are equal.")
                elif segment1 > segment2:
                    print("First segment is longer.")
                else:
                    print("Second segment is longer.")
            else:
                print("Segment lengths must be positive.")

        elif choice == "N":
            print("Exiting Triangle Angle Bisector Segment Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

triangleanglebisectorsegmentanalyzer()