def trianglereductionareapredictor():
    print("Triangle Reduction Area Predictor :")

    while True:
        print("\n1. Predict reduced triangle area")
        print("2. Calculate reduced area using corresponding sides")
        print("3. Calculate reduction scale factor from areas")
        print("4. Calculate reduced triangle dimensions")
        print("5. Calculate percentage area reduction")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            area = float(input("Enter original triangle area: "))
            scale = float(input("Enter reduction scale factor (0 to 1): "))

            if area <= 0 or not 0 < scale < 1:
                print("Enter a positive area and a scale factor between 0 and 1.")
            else:
                reduced_area = area * scale**2
                print("Predicted reduced area:", round(reduced_area, 4))

        elif choice == "2":
            area = float(input("Enter original triangle area: "))
            original_side = float(input("Enter original corresponding side: "))
            reduced_side = float(input("Enter reduced corresponding side: "))

            if min(area, original_side, reduced_side) <= 0:
                print("All values must be positive.")
            elif reduced_side >= original_side:
                print("Reduced side must be smaller than original side.")
            else:
                scale = reduced_side / original_side
                reduced_area = area * scale**2

                print("Reduction scale factor:", round(scale, 4))
                print("Reduced triangle area:", round(reduced_area, 4))

        elif choice == "3":
            original_area = float(input("Enter original triangle area: "))
            reduced_area = float(input("Enter reduced triangle area: "))

            if original_area <= 0 or reduced_area <= 0:
                print("Areas must be positive.")
            elif reduced_area >= original_area:
                print("Reduced area must be smaller than original area.")
            else:
                scale = (reduced_area / original_area)**0.5
                print("Reduction scale factor:", round(scale, 4))

        elif choice == "4":
            base = float(input("Enter original base: "))
            height = float(input("Enter original height: "))
            scale = float(input("Enter reduction scale factor (0 to 1): "))

            if min(base, height) <= 0 or not 0 < scale < 1:
                print("Enter positive dimensions and a scale factor between 0 and 1.")
            else:
                new_base = base * scale
                new_height = height * scale
                new_area = 0.5 * new_base * new_height

                print("Reduced base:", round(new_base, 4))
                print("Reduced height:", round(new_height, 4))
                print("Reduced area:", round(new_area, 4))

        elif choice == "5":
            original_area = float(input("Enter original triangle area: "))
            reduced_area = float(input("Enter reduced triangle area: "))

            if original_area <= 0 or reduced_area <= 0:
                print("Areas must be positive.")
            elif reduced_area >= original_area:
                print("Reduced area must be smaller than original area.")
            else:
                percentage = ((original_area - reduced_area) / original_area) * 100
                print("Area reduction percentage:", round(percentage, 2), "%")

        elif choice == "6":
            print("Exiting Triangle Reduction Area Predictor.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglereductionareapredictor()