def triangleareapredictor():
    while True:
        print("\nTriangle Area Scaling Predictor")
        print("1. Calculate Original Triangle Area")
        print("2. Predict Area After Scaling")
        print("3. Find Scale Factor from Areas")
        print("4. Calculate New Base and Height")
        print("5. Compare Two Triangle Areas")
        print("6. Calculate Area Increase or Decrease")
        print("7. Verify Area Scaling Relationship")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            base = float(input("Enter base: "))
            height = float(input("Enter height: "))

            if base > 0 and height > 0:
                area = 0.5 * base * height
                print("Triangle Area:", area)
            else:
                print("Base and height must be positive.")

        elif choice == "2":
            area = float(input("Enter original area: "))
            scale = float(input("Enter scale factor: "))

            if area > 0 and scale > 0:
                new_area = area * scale ** 2
                print("Predicted New Area:", new_area)
            else:
                print("Area and scale factor must be positive.")

        elif choice == "3":
            old_area = float(input("Enter original area: "))
            new_area = float(input("Enter new area: "))

            if old_area > 0 and new_area > 0:
                scale = (new_area / old_area) ** 0.5
                print("Scale Factor:", scale)
            else:
                print("Areas must be positive.")

        elif choice == "4":
            base = float(input("Enter original base: "))
            height = float(input("Enter original height: "))
            scale = float(input("Enter scale factor: "))

            if base > 0 and height > 0 and scale > 0:
                new_base = base * scale
                new_height = height * scale
                new_area = 0.5 * new_base * new_height

                print("New Base:", new_base)
                print("New Height:", new_height)
                print("New Area:", new_area)
            else:
                print("All values must be positive.")

        elif choice == "5":
            area1 = float(input("Enter first triangle area: "))
            area2 = float(input("Enter second triangle area: "))

            if area1 > 0 and area2 > 0:
                print("Area Ratio:", area1 / area2)

                if area1 > area2:
                    print("First triangle has a larger area.")
                elif area2 > area1:
                    print("Second triangle has a larger area.")
                else:
                    print("Both triangles have equal areas.")
            else:
                print("Areas must be positive.")

        elif choice == "6":
            old_area = float(input("Enter original area: "))
            new_area = float(input("Enter new area: "))

            if old_area > 0 and new_area > 0:
                difference = new_area - old_area
                percentage = abs(difference) / old_area * 100

                if difference > 0:
                    print("Area Increased By:", difference)
                    print("Percentage Increase:", percentage, "%")
                elif difference < 0:
                    print("Area Decreased By:", abs(difference))
                    print("Percentage Decrease:", percentage, "%")
                else:
                    print("Area remains unchanged.")

            else:
                print("Areas must be positive.")

        elif choice == "7":
            old_base = float(input("Enter original base: "))
            old_height = float(input("Enter original height: "))
            new_base = float(input("Enter new base: "))
            new_height = float(input("Enter new height: "))

            if old_base > 0 and old_height > 0 and new_base > 0 and new_height > 0:
                old_area = 0.5 * old_base * old_height
                new_area = 0.5 * new_base * new_height

                base_scale = new_base / old_base
                height_scale = new_height / old_height

                if abs(base_scale - height_scale) < 0.000001:
                    predicted_area = old_area * base_scale ** 2

                    print("Both dimensions have the same scale factor.")
                    print("Actual New Area:", new_area)
                    print("Predicted New Area:", predicted_area)
                    print("Area Scaling Relationship Verified.")
                else:
                    print("Base and height have different scale factors.")
                    print("Area Scaling Relationship is not verified.")

            else:
                print("All dimensions must be positive.")

        elif choice == "N":
            print("Exiting Triangle Area Scaling Predictor.")
            break

        else:
            print("Invalid choice. Please try again.")


triangleareapredictor()