def tangentsecanttheoremvalidator():
    while True:
        print("Tangent-Secant Theorem Validator :")
        print("1. Calculate Tangent Length")
        print("2. Calculate Secant Segment Product")
        print("3. Find External Secant Segment")
        print("4. Verify Tangent-Secant Theorem")
        print("5. Find Missing Secant Length")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            external = float(input("Enter external secant segment length: "))
            internal = float(input("Enter internal secant segment length: "))

            if external < 0 or internal < 0:
                print("Lengths cannot be negative.")
            else:
                tangent = (external * (external + internal)) ** 0.5
                print("Tangent length:", round(tangent, 2))

        elif choice == "2":
            external = float(input("Enter external secant segment length: "))
            internal = float(input("Enter internal secant segment length: "))

            if external < 0 or internal < 0:
                print("Lengths cannot be negative.")
            else:
                product = external * (external + internal)
                print("Secant segment product:", round(product, 2))

        elif choice == "3":
            tangent = float(input("Enter tangent length: "))
            total = float(input("Enter total secant length: "))

            if tangent < 0 or total <= 0:
                print("Enter valid values.")
            elif tangent ** 2 > total ** 2:
                print("Invalid values.")
            else:
                external = (tangent ** 2) / total
                print("External secant segment:", round(external, 2))

        elif choice == "4":
            tangent = float(input("Enter tangent length: "))
            external = float(input("Enter external secant segment: "))
            internal = float(input("Enter internal secant segment: "))

            if min(tangent, external, internal) < 0:
                print("Lengths cannot be negative.")
            else:
                tangent_product = tangent ** 2
                secant_product = external * (external + internal)

                print("Tangent square:", round(tangent_product, 2))
                print("Secant product:", round(secant_product, 2))

                if abs(tangent_product - secant_product) < 0.000001:
                    print("Tangent-Secant Theorem is verified.")
                else:
                    print("Tangent-Secant Theorem is not verified.")

        elif choice == "5":
            tangent = float(input("Enter tangent length: "))
            external = float(input("Enter external secant segment: "))

            if tangent < 0 or external <= 0:
                print("Enter valid values.")
            else:
                internal = (tangent ** 2 / external) - external

                if internal < 0:
                    print("Invalid values. No positive internal segment exists.")
                else:
                    print("Internal secant segment:", round(internal, 2))

        elif choice == "6":
            print("Exiting Tangent-Secant Theorem Validator.")
            break

        else:
            print("Invalid choice. Please try again.")

tangentsecanttheoremvalidator()