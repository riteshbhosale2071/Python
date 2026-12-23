import math

def arcandchordrelationshipanalyzer():

    while True:
        print("\nArc and Chord Relationship Analyzer")
        print("1. Calculate chord length from central angle")
        print("2. Calculate minor and major arc lengths")
        print("3. Calculate minor central angle from chord length")
        print("4. Calculate sagitta (arc height)")
        print("5. Compare two chords and their minor arcs")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                radius = float(input("Enter circle radius: "))
                angle = float(input("Enter central angle in degrees (0-180): "))

                if radius <= 0 or not 0 < angle <= 180:
                    print("Enter a positive radius and an angle above 0 up to 180.")
                    continue

                chord = 2 * radius * math.sin(math.radians(angle / 2))
                print("Chord length =", round(chord, 4))

            elif choice == "2":
                radius = float(input("Enter circle radius: "))
                angle = float(input("Enter minor central angle in degrees: "))

                if radius <= 0 or not 0 < angle <= 180:
                    print("Enter a positive radius and an angle above 0 up to 180.")
                    continue

                minor_arc = radius * math.radians(angle)
                major_arc = radius * math.radians(360 - angle)

                print("Minor arc length =", round(minor_arc, 4))
                print("Major arc length =", round(major_arc, 4))

            elif choice == "3":
                radius = float(input("Enter circle radius: "))
                chord = float(input("Enter chord length: "))

                if radius <= 0 or not 0 < chord <= 2 * radius:
                    print("Chord length must be positive and at most the diameter.")
                    continue

                angle = 2 * math.asin(chord / (2 * radius))
                print("Minor central angle =", round(math.degrees(angle), 4), "degrees")
                print("Minor arc length =", round(radius * angle, 4))

            elif choice == "4":
                radius = float(input("Enter circle radius: "))
                chord = float(input("Enter chord length: "))

                if radius <= 0 or not 0 < chord <= 2 * radius:
                    print("Chord length must be positive and at most the diameter.")
                    continue

                distance = math.sqrt(radius**2 - (chord / 2)**2)
                sagitta = radius - distance

                print("Distance from center to chord =", round(distance, 4))
                print("Minor arc height =", round(sagitta, 4))

            elif choice == "5":
                radius = float(input("Enter common circle radius: "))
                chord1 = float(input("Enter first chord length: "))
                chord2 = float(input("Enter second chord length: "))

                if radius <= 0 or not (
                    0 < chord1 <= 2 * radius and 0 < chord2 <= 2 * radius
                ):
                    print("Both chords must be positive and at most the diameter.")
                    continue

                arc1 = 2 * radius * math.asin(chord1 / (2 * radius))
                arc2 = 2 * radius * math.asin(chord2 / (2 * radius))

                print("First minor arc length =", round(arc1, 4))
                print("Second minor arc length =", round(arc2, 4))

                if math.isclose(chord1, chord2):
                    print("Both chords and their minor arcs are equal.")
                elif chord1 > chord2:
                    print("The first chord and its minor arc are longer.")
                else:
                    print("The second chord and its minor arc are longer.")

            elif choice == "6":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

arcandchordrelationshipanalyzer()