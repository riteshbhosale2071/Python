def similartriangleperimeterratio():
    print("Similar Triangle Perimeter Ratio Calculator :")

    while True:
        print("\n1. Calculate perimeter ratio")
        print("2. Find unknown perimeter")
        print("3. Find scale factor")
        print("4. Find unknown corresponding side")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            p1 = float(input("Enter perimeter of Triangle 1: "))
            p2 = float(input("Enter perimeter of Triangle 2: "))

            if p1 <= 0 or p2 <= 0:
                print("Perimeters must be positive.")
            else:
                print("Perimeter ratio (Triangle 1 : Triangle 2):",
                      round(p1 / p2, 4), ": 1")

        elif choice == "2":
            known_perimeter = float(input("Enter known triangle perimeter: "))
            known_side = float(input("Enter corresponding side of known triangle: "))
            unknown_side = float(input("Enter corresponding side of other triangle: "))

            if min(known_perimeter, known_side, unknown_side) <= 0:
                print("All values must be positive.")
            else:
                unknown_perimeter = known_perimeter * unknown_side / known_side
                print("Unknown triangle perimeter:", round(unknown_perimeter, 4))

        elif choice == "3":
            p1 = float(input("Enter perimeter of Triangle 1: "))
            p2 = float(input("Enter perimeter of Triangle 2: "))

            if p1 <= 0 or p2 <= 0:
                print("Perimeters must be positive.")
            else:
                scale_factor = p2 / p1
                print("Scale factor from Triangle 1 to Triangle 2:",
                      round(scale_factor, 4))

        elif choice == "4":
            side1 = float(input("Enter known side of Triangle 1: "))
            side2 = float(input("Enter corresponding side of Triangle 2: "))
            target_side = float(input("Enter another side of Triangle 1: "))

            if min(side1, side2, target_side) <= 0:
                print("Side lengths must be positive.")
            else:
                scale_factor = side2 / side1
                unknown_side = target_side * scale_factor
                print("Unknown corresponding side:", round(unknown_side, 4))

        elif choice == "5":
            print("Exiting Similar Triangle Perimeter Ratio Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

similartriangleperimeterratio()