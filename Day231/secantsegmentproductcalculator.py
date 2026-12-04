def secantsegmentproductcalculator():
    while True:
        print("Secant Segment Product Calculator :")
        print("1. Calculate Secant Segment Product")
        print("2. Find External Segment")
        print("3. Find Internal Segment")
        print("4. Find Total Secant Length")
        print("5. Verify Secant Segment Product Theorem")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            external = float(input("Enter external segment length: "))
            internal = float(input("Enter internal segment length: "))

            if external < 0 or internal < 0:
                print("Lengths cannot be negative.")
            else:
                total = external + internal
                product = external * total
                print("Secant segment product:", round(product, 2))

        elif choice == "2":
            product = float(input("Enter secant segment product: "))
            total = float(input("Enter total secant length: "))

            if product < 0 or total <= 0:
                print("Enter valid values.")
            elif product / total < 0:
                print("Invalid values.")
            else:
                external = product / total
                print("External segment length:", round(external, 2))

        elif choice == "3":
            external = float(input("Enter external segment length: "))
            product = float(input("Enter secant segment product: "))

            if external <= 0 or product < 0:
                print("Enter valid values.")
            else:
                total = product / external
                internal = total - external

                if internal < 0:
                    print("Invalid values. Product is too small.")
                else:
                    print("Internal segment length:", round(internal, 2))

        elif choice == "4":
            external = float(input("Enter external segment length: "))
            internal = float(input("Enter internal segment length: "))

            if external < 0 or internal < 0:
                print("Lengths cannot be negative.")
            else:
                total = external + internal
                print("Total secant length:", round(total, 2))

        elif choice == "5":
            external1 = float(input("Enter external segment of first secant: "))
            internal1 = float(input("Enter internal segment of first secant: "))
            external2 = float(input("Enter external segment of second secant: "))
            internal2 = float(input("Enter internal segment of second secant: "))

            if min(external1, internal1, external2, internal2) < 0:
                print("Lengths cannot be negative.")
            else:
                product1 = external1 * (external1 + internal1)
                product2 = external2 * (external2 + internal2)

                print("First secant product:", round(product1, 2))
                print("Second secant product:", round(product2, 2))

                if abs(product1 - product2) < 0.000001:
                    print("Secant Segment Product Theorem is verified.")
                else:
                    print("Secant Segment Product Theorem is not verified.")

        elif choice == "6":
            print("Exiting Secant Segment Product Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

secantsegmentproductcalculator()