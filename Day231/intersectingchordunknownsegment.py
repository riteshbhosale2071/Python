def intersectingchordunknownsegment():
    while True:
        print("Intersecting Chord Unknown Segment :")
        print("1. Find First Unknown Segment")
        print("2. Find Second Unknown Segment")
        print("3. Calculate Chord Product")
        print("4. Verify Intersecting Chord Theorem")
        print("5. Find Missing Chord Length")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first known segment length: "))
            b = float(input("Enter second known segment length: "))
            c = float(input("Enter third known segment length: "))

            if min(a, b, c) <= 0:
                print("Lengths must be positive.")
            else:
                d = (a * b) / c
                print("Unknown fourth segment length:", round(d, 2))

        elif choice == "2":
            a = float(input("Enter first known segment length: "))
            b = float(input("Enter second known segment length: "))
            c = float(input("Enter third known segment length: "))

            if min(a, b, c) <= 0:
                print("Lengths must be positive.")
            else:
                d = (a * b) / c
                print("Unknown fourth segment length:", round(d, 2))

        elif choice == "3":
            a = float(input("Enter first segment length: "))
            b = float(input("Enter second segment length: "))

            if a <= 0 or b <= 0:
                print("Lengths must be positive.")
            else:
                product = a * b
                print("Chord segment product:", round(product, 2))

        elif choice == "4":
            a = float(input("Enter first segment of first chord: "))
            b = float(input("Enter second segment of first chord: "))
            c = float(input("Enter first segment of second chord: "))
            d = float(input("Enter second segment of second chord: "))

            if min(a, b, c, d) <= 0:
                print("Lengths must be positive.")
            else:
                product1 = a * b
                product2 = c * d

                print("First chord product:", round(product1, 2))
                print("Second chord product:", round(product2, 2))

                if abs(product1 - product2) < 0.000001:
                    print("Intersecting Chord Theorem is verified.")
                else:
                    print("Intersecting Chord Theorem is not verified.")

        elif choice == "5":
            product = float(input("Enter chord segment product: "))
            known = float(input("Enter known segment length: "))

            if product <= 0 or known <= 0:
                print("Enter positive values.")
            else:
                unknown = product / known
                total = known + unknown
                print("Unknown segment length:", round(unknown, 2))
                print("Total chord length:", round(total, 2))

        elif choice == "6":
            print("Exiting Intersecting Chord Unknown Segment Finder.")
            break

        else:
            print("Invalid choice. Please try again.")

intersectingchordunknownsegment()