def bptsegmentmeasurementcalculator():
    print("BPT Segment Measurement Calculator :")

    while True:
        print("\n1. Calculate segment length using BPT")
        print("2. Calculate unknown proportional segment")
        print("3. Verify Basic Proportionality Theorem")
        print("4. Calculate division ratio")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            ab = float(input("Enter total first side (AB): "))
            ac = float(input("Enter total second side (AC): "))
            ad = float(input("Enter segment on first side (AD): "))

            if min(ab, ac, ad) <= 0 or ad >= ab:
                print("Enter valid positive lengths. AD must be smaller than AB.")
            else:
                ae = (ad * ac) / ab
                print("Corresponding segment AE:", round(ae, 4))
                print("Remaining segment EC:", round(ac - ae, 4))

        elif choice == "2":
            a = float(input("Enter first segment: "))
            b = float(input("Enter second segment: "))
            c = float(input("Enter third segment: "))

            if min(a, b, c) <= 0:
                print("All segment lengths must be positive.")
            else:
                missing = (b * c) / a
                print("Unknown proportional segment:", round(missing, 4))

        elif choice == "3":
            ad = float(input("Enter AD: "))
            db = float(input("Enter DB: "))
            ae = float(input("Enter AE: "))
            ec = float(input("Enter EC: "))

            if min(ad, db, ae, ec) <= 0:
                print("All segment lengths must be positive.")
            else:
                ratio1 = ad / db
                ratio2 = ae / ec

                print("AD / DB =", round(ratio1, 4))
                print("AE / EC =", round(ratio2, 4))

                if abs(ratio1 - ratio2) < 0.000001:
                    print("BPT is satisfied: the corresponding segments are proportional.")
                else:
                    print("BPT is not satisfied.")

        elif choice == "4":
            first = float(input("Enter first segment: "))
            second = float(input("Enter second segment: "))

            if min(first, second) <= 0:
                print("Segment lengths must be positive.")
            else:
                total = first + second
                print("Total length:", round(total, 4))
                print("Division ratio:", round(first / second, 4), ": 1")
                print("First segment percentage:", round(first / total * 100, 2), "%")
                print("Second segment percentage:", round(second / total * 100, 2), "%")

        elif choice == "5":
            print("Exiting BPT Segment Measurement Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

bptsegmentmeasurementcalculator()