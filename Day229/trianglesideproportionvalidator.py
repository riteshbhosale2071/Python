def trianglesideproportionvalidator():
    print("Triangle Side Proportion Validator :")

    while True:
        print("\n1. Check if two triangles are proportional")
        print("2. Check missing corresponding side")
        print("3. Validate triangle side lengths")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nEnter sides of Triangle 1:")
            a1 = float(input("Side 1: "))
            b1 = float(input("Side 2: "))
            c1 = float(input("Side 3: "))

            print("\nEnter corresponding sides of Triangle 2:")
            a2 = float(input("Side 1: "))
            b2 = float(input("Side 2: "))
            c2 = float(input("Side 3: "))

            if min(a1, b1, c1, a2, b2, c2) <= 0:
                print("Sides must be positive.")
                continue

            ratios = [a2 / a1, b2 / b1, c2 / c1]

            if max(ratios) - min(ratios) < 0.000001:
                print("The triangles have proportional corresponding sides.")
                print("Scale factor:", round(ratios[0], 4))
            else:
                print("The corresponding sides are not proportional.")

        elif choice == "2":
            known1 = float(input("Enter first known side: "))
            corresponding1 = float(input("Enter its corresponding side: "))
            known2 = float(input("Enter second known side: "))

            if known1 <= 0 or corresponding1 <= 0 or known2 <= 0:
                print("All sides must be positive.")
                continue

            missing = (corresponding1 * known2) / known1
            print("Missing corresponding side:", round(missing, 4))

        elif choice == "3":
            a = float(input("Enter side 1: "))
            b = float(input("Enter side 2: "))
            c = float(input("Enter side 3: "))

            if min(a, b, c) <= 0:
                print("Side lengths must be positive.")
            elif a + b > c and a + c > b and b + c > a:
                print("Valid triangle: the triangle inequality is satisfied.")
            else:
                print("Invalid triangle: the triangle inequality is not satisfied.")

        elif choice == "4":
            print("Exiting Triangle Side Proportion Validator.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglesideproportionvalidator()