def intersectingsecantcalculator():
    while True:
        print("Intersecting Secant Calculator :")
        print("1. Calculate First Secant Product")
        print("2. Calculate Second Secant Product")
        print("3. Verify Intersecting Secant Theorem")
        print("4. Find Missing External Segment")
        print("5. Find Missing Internal Segment")
        print("6. Find Total Secant Length")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            external = float(input("Enter external segment length: "))
            internal = float(input("Enter internal segment length: "))

            if external <= 0 or internal < 0:
                print("Enter valid lengths.")
            else:
                product = external * (external + internal)
                print("First secant product:", round(product, 2))

        elif choice == "2":
            external = float(input("Enter external segment length: "))
            internal = float(input("Enter internal segment length: "))

            if external <= 0 or internal < 0:
                print("Enter valid lengths.")
            else:
                product = external * (external + internal)
                print("Second secant product:", round(product, 2))

        elif choice == "3":
            external1 = float(input("Enter external segment of first secant: "))
            internal1 = float(input("Enter internal segment of first secant: "))
            external2 = float(input("Enter external segment of second secant: "))
            internal2 = float(input("Enter internal segment of second secant: "))

            if min(external1, external2) <= 0 or min(internal1, internal2) < 0:
                print("Enter valid lengths.")
            else:
                product1 = external1 * (external1 + internal1)
                product2 = external2 * (external2 + internal2)

                print("First secant product:", round(product1, 2))
                print("Second secant product:", round(product2, 2))

                if abs(product1 - product2) < 0.000001:
                    print("Intersecting Secant Theorem is verified.")
                else:
                    print("Intersecting Secant Theorem is not verified.")

        elif choice == "4":
            product = float(input("Enter secant product: "))
            total = float(input("Enter total secant length: "))

            if product < 0 or total <= 0:
                print("Enter valid values.")
            else:
                external = product / total
                print("External segment length:", round(external, 2))

        elif choice == "5":
            external = float(input("Enter external segment length: "))
            product = float(input("Enter secant product: "))

            if external <= 0 or product < 0:
                print("Enter valid values.")
            else:
                total = product / external
                internal = total - external

                if internal < 0:
                    print("Invalid values. No positive internal segment exists.")
                else:
                    print("Internal segment length:", round(internal, 2))

        elif choice == "6":
            external = float(input("Enter external segment length: "))
            internal = float(input("Enter internal segment length: "))

            if external <= 0 or internal < 0:
                print("Enter valid lengths.")
            else:
                total = external + internal
                print("Total secant length:", round(total, 2))

        elif choice == "7":
            print("Exiting Intersecting Secant Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

intersectingsecantcalculator()