def triangleenlargementareapredictor():
    print("Triangle Enlargement Area Predictor :")

    while True:
        print("\n1. Predict enlarged triangle area")
        print("2. Calculate area using scale factor")
        print("3. Calculate scale factor from areas")
        print("4. Calculate enlarged triangle dimensions")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            area = float(input("Enter original triangle area: "))
            scale = float(input("Enter enlargement scale factor: "))

            if area <= 0 or scale <= 0:
                print("Area and scale factor must be positive.")
            else:
                new_area = area * scale**2
                print("Predicted enlarged area:", round(new_area, 4))

        elif choice == "2":
            area = float(input("Enter original triangle area: "))
            old_side = float(input("Enter original corresponding side: "))
            new_side = float(input("Enter enlarged corresponding side: "))

            if min(area, old_side, new_side) <= 0:
                print("All values must be positive.")
            else:
                scale = new_side / old_side
                new_area = area * scale**2

                print("Scale factor:", round(scale, 4))
                print("Enlarged triangle area:", round(new_area, 4))

        elif choice == "3":
            original_area = float(input("Enter original triangle area: "))
            enlarged_area = float(input("Enter enlarged triangle area: "))

            if original_area <= 0 or enlarged_area <= 0:
                print("Areas must be positive.")
            else:
                scale = (enlarged_area / original_area)**0.5
                print("Enlargement scale factor:", round(scale, 4))

        elif choice == "4":
            base = float(input("Enter original base: "))
            height = float(input("Enter original height: "))
            scale = float(input("Enter enlargement scale factor: "))

            if min(base, height, scale) <= 0:
                print("All values must be positive.")
            else:
                new_base = base * scale
                new_height = height * scale
                new_area = 0.5 * new_base * new_height

                print("Enlarged base:", round(new_base, 4))
                print("Enlarged height:", round(new_height, 4))
                print("Enlarged area:", round(new_area, 4))

        elif choice == "5":
            print("Exiting Triangle Enlargement Area Predictor.")
            break

        else:
            print("Invalid choice. Please try again.")

triangleenlargementareapredictor()