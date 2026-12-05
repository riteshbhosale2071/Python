def twocirclecommonchordcalculator():
    import math

    while True:
        print("Two-Circle Common Chord Calculator :")
        print("1. Calculate Common Chord Length")
        print("2. Calculate Distance from First Center to Chord")
        print("3. Calculate Distance from Second Center to Chord")
        print("4. Find Radius of First Circle")
        print("5. Find Radius of Second Circle")
        print("6. Verify Common Chord")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d <= 0:
                print("Enter positive values.")
            elif d >= r1 + r2 or d <= abs(r1 - r2):
                print("The circles do not intersect at two distinct points.")
            else:
                x = (d**2 + r1**2 - r2**2) / (2 * d)
                h = math.sqrt(r1**2 - x**2)
                chord = 2 * h
                print("Common chord length:", round(chord, 2))

        elif choice == "2":
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d <= 0:
                print("Enter positive values.")
            elif d >= r1 + r2 or d <= abs(r1 - r2):
                print("The circles do not intersect at two distinct points.")
            else:
                distance = (d**2 + r1**2 - r2**2) / (2 * d)
                print("Distance from first center to chord:", round(distance, 2))

        elif choice == "3":
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d <= 0:
                print("Enter positive values.")
            elif d >= r1 + r2 or d <= abs(r1 - r2):
                print("The circles do not intersect at two distinct points.")
            else:
                distance = (d**2 + r2**2 - r1**2) / (2 * d)
                print("Distance from second center to chord:", round(distance, 2))

        elif choice == "4":
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))
            x = float(input("Enter distance from first center to chord: "))

            if r2 <= 0 or d <= 0 or x < 0 or x > d:
                print("Enter valid values.")
            else:
                r1_squared = x**2 + (r2**2 - (d - x)**2)
                if r1_squared <= 0:
                    print("No valid radius exists.")
                else:
                    r1 = math.sqrt(r1_squared)
                    print("Radius of first circle:", round(r1, 2))

        elif choice == "5":
            r1 = float(input("Enter radius of first circle: "))
            d = float(input("Enter distance between centers: "))
            x = float(input("Enter distance from first center to chord: "))

            if r1 <= 0 or d <= 0 or x < 0 or x > d:
                print("Enter valid values.")
            else:
                r2_squared = r1**2 + d**2 - 2 * d * x
                if r2_squared <= 0:
                    print("No valid radius exists.")
                else:
                    r2 = math.sqrt(r2_squared)
                    print("Radius of second circle:", round(r2, 2))

        elif choice == "6":
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))
            chord = float(input("Enter given common chord length: "))

            if r1 <= 0 or r2 <= 0 or d <= 0 or chord <= 0:
                print("Enter positive values.")
            elif d >= r1 + r2 or d <= abs(r1 - r2):
                print("The circles do not intersect at two distinct points.")
            else:
                x = (d**2 + r1**2 - r2**2) / (2 * d)
                expected = 2 * math.sqrt(r1**2 - x**2)

                print("Calculated common chord:", round(expected, 2))
                print("Given common chord:", round(chord, 2))

                if abs(expected - chord) < 0.000001:
                    print("Common chord is verified.")
                else:
                    print("Common chord is not verified.")

        elif choice == "7":
            print("Exiting Two-Circle Common Chord Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

twocirclecommonchordcalculator()