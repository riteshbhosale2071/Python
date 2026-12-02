def triangleangleequalityanalyzer():
    print("Triangle Angle Equality Analyzer :")

    while True:
        print("\n1. Check whether two angles are equal")
        print("2. Check whether a triangle is equilateral")
        print("3. Check whether a triangle is isosceles")
        print("4. Find missing angle using angle equality")
        print("5. Verify triangle angle sum")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first angle in degrees: "))
            b = float(input("Enter second angle in degrees: "))

            if not 0 <= a <= 180 or not 0 <= b <= 180:
                print("Angles must be between 0 and 180 degrees.")
            elif abs(a - b) < 0.000001:
                print("Both angles are equal.")
            else:
                print("The angles are not equal.")

        elif choice == "2":
            a = float(input("Enter first angle: "))
            b = float(input("Enter second angle: "))
            c = float(input("Enter third angle: "))

            if min(a, b, c) <= 0 or abs(a + b + c - 180) > 0.000001:
                print("Invalid triangle angles.")
            elif abs(a - b) < 0.000001 and abs(b - c) < 0.000001:
                print("The triangle is equilateral.")
            else:
                print("The triangle is not equilateral.")

        elif choice == "3":
            a = float(input("Enter first angle: "))
            b = float(input("Enter second angle: "))
            c = float(input("Enter third angle: "))

            if min(a, b, c) <= 0 or abs(a + b + c - 180) > 0.000001:
                print("Invalid triangle angles.")
            elif (abs(a - b) < 0.000001 or
                  abs(b - c) < 0.000001 or
                  abs(a - c) < 0.000001):
                print("The triangle is isosceles.")
            else:
                print("The triangle is not isosceles.")

        elif choice == "4":
            a = float(input("Enter first known angle: "))
            b = float(input("Enter second known angle: "))

            if a <= 0 or b <= 0 or a + b >= 180:
                print("Enter valid angles whose sum is less than 180.")
            else:
                missing = 180 - a - b
                print("Missing third angle:", round(missing, 4), "degrees")

        elif choice == "5":
            a = float(input("Enter first angle: "))
            b = float(input("Enter second angle: "))
            c = float(input("Enter third angle: "))

            if min(a, b, c) <= 0 or max(a, b, c) >= 180:
                print("Invalid triangle angles.")
            elif abs(a + b + c - 180) < 0.000001:
                print("Valid: the sum of the angles is 180 degrees.")
            else:
                print("Invalid: the angle sum is not 180 degrees.")

        elif choice == "6":
            print("Exiting Triangle Angle Equality Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

triangleangleequalityanalyzer()