import math

def circlegeometryproperty():
    print("Circle Geometry Property Analyzer")
    print("1. Calculate Radius, Diameter and Circumference")
    print("2. Calculate Chord Length")
    print("3. Calculate Arc Length")
    print("4. Calculate Sector Area")
    print("5. Verify Perpendicular Radius and Tangent")
    print("6. Calculate Tangent Length")
    print("7. Check Cyclic Quadrilateral Property")
    print("8. Verify Equal Chords and Equal Angles")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        radius = float(input("Enter circle radius: "))
        if radius <= 0:
            print("Radius must be positive.")
            return

        print("Diameter =", round(2 * radius, 2))
        print("Circumference =", round(2 * math.pi * radius, 2))
        print("Area =", round(math.pi * radius ** 2, 2))

    elif choice == "2":
        radius = float(input("Enter circle radius: "))
        angle = float(input("Enter central angle in degrees: "))

        if radius <= 0 or not 0 <= angle <= 180:
            print("Invalid measurements.")
            return

        chord = 2 * radius * math.sin(math.radians(angle / 2))
        print("Chord Length =", round(chord, 2))

    elif choice == "3":
        radius = float(input("Enter circle radius: "))
        angle = float(input("Enter central angle in degrees: "))

        if radius <= 0 or not 0 <= angle <= 360:
            print("Invalid measurements.")
            return

        arc = (angle / 360) * 2 * math.pi * radius
        print("Arc Length =", round(arc, 2))

    elif choice == "4":
        radius = float(input("Enter circle radius: "))
        angle = float(input("Enter central angle in degrees: "))

        if radius <= 0 or not 0 <= angle <= 360:
            print("Invalid measurements.")
            return

        area = (angle / 360) * math.pi * radius ** 2
        print("Sector Area =", round(area, 2))

    elif choice == "5":
        angle = float(input("Enter angle between radius and tangent in degrees: "))

        if not 0 <= angle <= 180:
            print("Invalid angle.")
            return

        if math.isclose(angle, 90, abs_tol=1e-6):
            print("Radius is perpendicular to the tangent.")
        else:
            print("Radius is not perpendicular to the tangent.")

    elif choice == "6":
        distance = float(input("Enter distance from external point to circle centre: "))
        radius = float(input("Enter circle radius: "))

        if radius <= 0 or distance <= radius:
            print("External point must be outside the circle.")
            return

        tangent = math.sqrt(distance ** 2 - radius ** 2)
        print("Tangent Length =", round(tangent, 2))

    elif choice == "7":
        a = float(input("Enter first angle of cyclic quadrilateral: "))
        b = float(input("Enter opposite angle: "))
        c = float(input("Enter third angle: "))
        d = float(input("Enter fourth angle: "))

        if min(a, b, c, d) <= 0 or max(a, b, c, d) >= 180:
            print("Invalid angles.")
            return

        if (math.isclose(a + b, 180, abs_tol=1e-6)
                and math.isclose(c + d, 180, abs_tol=1e-6)):
            print("Cyclic quadrilateral property is verified.")
        else:
            print("Opposite angles are not supplementary.")

    elif choice == "8":
        chord1 = float(input("Enter first chord length: "))
        chord2 = float(input("Enter second chord length: "))
        angle1 = float(input("Enter angle subtended by first chord: "))
        angle2 = float(input("Enter angle subtended by second chord: "))

        if min(chord1, chord2) <= 0:
            print("Chord lengths must be positive.")
            return

        if (math.isclose(chord1, chord2, rel_tol=1e-6)
                and math.isclose(angle1, angle2, abs_tol=1e-6)):
            print("Equal chords subtend equal angles.")
        else:
            print("The given measurements do not establish this property.")

    else:
        print("Invalid choice.")

circlegeometryproperty()