import math

def hypotenuseratiocalculator():

    while True:
        print("\nHypotenuse Ratio Calculator")
        print("1. Calculate Hypotenuse Using Two Sides")
        print("2. Calculate Hypotenuse Using Opposite Side")
        print("3. Calculate Hypotenuse Using Adjacent Side")
        print("4. Calculate Opposite Side")
        print("5. Calculate Adjacent Side")
        print("6. Calculate Sine and Cosine Ratios")
        print("7. Calculate Hypotenuse Using Side Ratio")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                hypotenuse = math.sqrt(a ** 2 + b ** 2)
                print("Hypotenuse:", round(hypotenuse, 2))
            else:
                print("Sides must be positive.")

        elif choice == "2":
            opposite = float(input("Enter opposite side: "))
            angle = float(input("Enter angle in degrees: "))

            if opposite > 0 and 0 < angle < 90:
                hypotenuse = opposite / math.sin(math.radians(angle))
                print("Hypotenuse:", round(hypotenuse, 2))
            else:
                print("Enter a positive side and an acute angle.")

        elif choice == "3":
            adjacent = float(input("Enter adjacent side: "))
            angle = float(input("Enter angle in degrees: "))

            if adjacent > 0 and 0 < angle < 90:
                hypotenuse = adjacent / math.cos(math.radians(angle))
                print("Hypotenuse:", round(hypotenuse, 2))
            else:
                print("Enter a positive side and an acute angle.")

        elif choice == "4":
            hypotenuse = float(input("Enter hypotenuse: "))
            angle = float(input("Enter angle in degrees: "))

            if hypotenuse > 0 and 0 < angle < 90:
                opposite = hypotenuse * math.sin(math.radians(angle))
                print("Opposite Side:", round(opposite, 2))
            else:
                print("Enter a positive hypotenuse and an acute angle.")

        elif choice == "5":
            hypotenuse = float(input("Enter hypotenuse: "))
            angle = float(input("Enter angle in degrees: "))

            if hypotenuse > 0 and 0 < angle < 90:
                adjacent = hypotenuse * math.cos(math.radians(angle))
                print("Adjacent Side:", round(adjacent, 2))
            else:
                print("Enter a positive hypotenuse and an acute angle.")

        elif choice == "6":
            opposite = float(input("Enter opposite side: "))
            adjacent = float(input("Enter adjacent side: "))

            if opposite > 0 and adjacent > 0:
                hypotenuse = math.sqrt(opposite ** 2 + adjacent ** 2)
                print("Hypotenuse:", round(hypotenuse, 2))
                print("Sine Ratio:", round(opposite / hypotenuse, 4))
                print("Cosine Ratio:", round(adjacent / hypotenuse, 4))
                print("Tangent Ratio:", round(opposite / adjacent, 4))
            else:
                print("Sides must be positive.")

        elif choice == "7":
            side = float(input("Enter known side length: "))
            side_ratio = float(input("Enter known side's ratio part: "))
            hyp_ratio = float(input("Enter hypotenuse's ratio part: "))

            if side > 0 and hyp_ratio > side_ratio > 0:
                hypotenuse = side * hyp_ratio / side_ratio
                print("Hypotenuse:", round(hypotenuse, 2))
            else:
                print("Enter valid values for a right triangle.")

        elif choice == "8":
            print("Exiting Hypotenuse Ratio Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

hypotenuseratiocalculator()