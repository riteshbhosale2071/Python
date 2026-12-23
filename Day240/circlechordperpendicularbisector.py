def circlechordperpendicularbisector():
    import math

    while True:
        print("\nCircle Chord Perpendicular Bisector Analyzer ")
        print("1. Calculate chord length")
        print("2. Calculate distance from center to chord")
        print("3. Calculate radius of circle")
        print("4. Calculate chord midpoint")
        print("5. Calculate perpendicular bisector equation")
        print("6. Calculate minor arc central angle")
        print("7. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                radius = float(input("Enter radius: "))
                distance = float(input("Enter distance from center to chord: "))

                if radius <= 0 or not 0 <= distance < radius:
                    print("Distance must be non-negative and less than radius.")
                    continue

                half_chord = math.sqrt(radius**2 - distance**2)
                chord = 2 * half_chord

                print("Half chord length =", round(half_chord, 4))
                print("Chord length =", round(chord, 4))

            elif choice == "2":
                radius = float(input("Enter radius: "))
                chord = float(input("Enter chord length: "))

                if radius <= 0 or not 0 < chord <= 2 * radius:
                    print("Chord must be positive and cannot exceed diameter.")
                    continue

                distance = math.sqrt(radius**2 - (chord / 2)**2)

                print("Distance from center to chord =", round(distance, 4))

            elif choice == "3":
                chord = float(input("Enter chord length: "))
                distance = float(input("Enter distance from center to chord: "))

                if chord <= 0 or distance < 0:
                    print("Enter valid dimensions.")
                    continue

                radius = math.hypot(chord / 2, distance)

                print("Radius =", round(radius, 4))
                print("Diameter =", round(2 * radius, 4))

            elif choice == "4":
                x1 = float(input("Enter X coordinate of endpoint A: "))
                y1 = float(input("Enter Y coordinate of endpoint A: "))
                x2 = float(input("Enter X coordinate of endpoint B: "))
                y2 = float(input("Enter Y coordinate of endpoint B: "))

                if x1 == x2 and y1 == y2:
                    print("Chord endpoints must be different.")
                    continue

                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2

                print("Chord midpoint =", (round(mx, 4), round(my, 4)))
                print("Chord length =", round(math.hypot(x2 - x1, y2 - y1), 4))

            elif choice == "5":
                x1 = float(input("Enter X coordinate of endpoint A: "))
                y1 = float(input("Enter Y coordinate of endpoint A: "))
                x2 = float(input("Enter X coordinate of endpoint B: "))
                y2 = float(input("Enter Y coordinate of endpoint B: "))

                if x1 == x2 and y1 == y2:
                    print("Chord endpoints must be different.")
                    continue

                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2

                a = x2 - x1
                b = y2 - y1
                c = a * mx + b * my

                print("Midpoint =", (round(mx, 4), round(my, 4)))
                print("Perpendicular bisector equation:")
                print(f"{a:.4f}x {b:+.4f}y = {c:.4f}")

            elif choice == "6":
                radius = float(input("Enter radius: "))
                chord = float(input("Enter chord length: "))

                if radius <= 0 or not 0 < chord <= 2 * radius:
                    print("Enter valid radius and chord length.")
                    continue

                angle = 2 * math.degrees(math.asin(chord / (2 * radius)))

                print("Minor arc central angle =", round(angle, 4), "degrees")

            elif choice == "7":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

circlechordperpendicularbisector()