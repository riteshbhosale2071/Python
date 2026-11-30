import math

def circleintersectionandchordmanagement():
    print("Circle Intersection and Chord Management System")
    print("1. Calculate Chord Length")
    print("2. Calculate Distance from Centre to Chord")
    print("3. Calculate Intersection Points of Two Circles")
    print("4. Check Whether Two Circles Intersect")
    print("5. Calculate Common Chord Length")
    print("6. Verify Equal Chords")
    print("7. Calculate Chord Length from Central Angle")
    print("8. Calculate Circle Intersection Area")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        radius = float(input("Enter circle radius: "))
        distance = float(input("Enter distance from centre to chord: "))

        if radius <= 0 or not 0 <= distance <= radius:
            print("Invalid measurements.")
            return

        chord = 2 * math.sqrt(radius ** 2 - distance ** 2)
        print("Chord Length =", round(chord, 2))

    elif choice == "2":
        radius = float(input("Enter circle radius: "))
        chord = float(input("Enter chord length: "))

        if radius <= 0 or chord <= 0 or chord > 2 * radius:
            print("Invalid measurements.")
            return

        distance = math.sqrt(radius ** 2 - (chord / 2) ** 2)
        print("Distance from Centre =", round(distance, 2))

    elif choice in ("3", "4", "5", "8"):
        x1 = float(input("Enter first circle centre X-coordinate: "))
        y1 = float(input("Enter first circle centre Y-coordinate: "))
        r1 = float(input("Enter first circle radius: "))

        x2 = float(input("Enter second circle centre X-coordinate: "))
        y2 = float(input("Enter second circle centre Y-coordinate: "))
        r2 = float(input("Enter second circle radius: "))

        if r1 <= 0 or r2 <= 0:
            print("Radii must be positive.")
            return

        dx = x2 - x1
        dy = y2 - y1
        d = math.hypot(dx, dy)

        if math.isclose(d, 0, abs_tol=1e-10) and math.isclose(r1, r2, rel_tol=1e-9):
            print("Circles are coincident.")
            if choice == "8":
                print("Intersection area =", round(math.pi * r1 ** 2, 2))
            return

        if choice == "4":
            if d > r1 + r2:
                print("Circles are separate.")
            elif math.isclose(d, r1 + r2, rel_tol=1e-9):
                print("Circles touch externally.")
            elif d < abs(r1 - r2):
                print("One circle lies inside the other without intersection.")
            elif math.isclose(d, abs(r1 - r2), rel_tol=1e-9):
                print("Circles touch internally.")
            else:
                print("Circles intersect at two points.")

        elif choice in ("3", "5"):
            if d == 0 or d > r1 + r2 or d < abs(r1 - r2):
                print("No unique common chord or intersection points.")
                return

            a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
            h_squared = r1 ** 2 - a ** 2

            if h_squared < -1e-9:
                print("No real intersection points.")
                return

            h = math.sqrt(max(0, h_squared))
            xm = x1 + a * dx / d
            ym = y1 + a * dy / d

            if choice == "3":
                if math.isclose(h, 0, abs_tol=1e-9):
                    print("Intersection Point =", (round(xm, 2), round(ym, 2)))
                else:
                    px = -dy * h / d
                    py = dx * h / d
                    print("First Intersection =", (round(xm + px, 2), round(ym + py, 2)))
                    print("Second Intersection =", (round(xm - px, 2), round(ym - py, 2)))
            else:
                print("Common Chord Length =", round(2 * h, 2))

        elif choice == "8":
            if d >= r1 + r2:
                area = 0
            elif d <= abs(r1 - r2):
                area = math.pi * min(r1, r2) ** 2
            else:
                angle1 = math.acos((d ** 2 + r1 ** 2 - r2 ** 2) / (2 * d * r1))
                angle2 = math.acos((d ** 2 + r2 ** 2 - r1 ** 2) / (2 * d * r2))
                area = (r1 ** 2 * angle1 + r2 ** 2 * angle2 -
                        0.5 * math.sqrt((-d + r1 + r2) * (d + r1 - r2) *
                                        (d - r1 + r2) * (d + r1 + r2)))

            print("Common Intersection Area =", round(area, 2), "square units")

    elif choice == "6":
        radius = float(input("Enter common circle radius: "))
        chord1 = float(input("Enter first chord length: "))
        chord2 = float(input("Enter second chord length: "))

        if radius <= 0 or min(chord1, chord2) <= 0 or max(chord1, chord2) > 2 * radius:
            print("Invalid measurements.")
            return

        if math.isclose(chord1, chord2, rel_tol=1e-9):
            print("Both chords are equal.")
        else:
            print("Chords are not equal.")

    elif choice == "7":
        radius = float(input("Enter circle radius: "))
        angle = float(input("Enter central angle in degrees: "))

        if radius <= 0 or not 0 <= angle <= 180:
            print("Invalid measurements.")
            return

        chord = 2 * radius * math.sin(math.radians(angle / 2))
        print("Chord Length =", round(chord, 2))

    else:
        print("Invalid choice.")

circleintersectionandchordmanagement()