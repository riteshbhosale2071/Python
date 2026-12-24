import math

def compassconstructionmeasurement():
    while True:
        print("\nCompass Construction Measurement Calculator")
        print("1. Calculate compass opening from radius")
        print("2. Calculate radius from diameter")
        print("3. Calculate circle circumference")
        print("4. Calculate chord length")
        print("5. Calculate arc length")
        print("6. Calculate distance between intersection points of two circles")
        print("7. Calculate perpendicular bisector measurements")
        print("8. Check feasibility of two intersecting arcs")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            diameter = float(input("Enter required circle diameter (cm): "))

            if diameter > 0:
                radius = diameter / 2
                print("Required compass opening:", round(radius, 2), "cm")
            else:
                print("Diameter must be positive.")

        elif choice == "2":
            diameter = float(input("Enter circle diameter (cm): "))

            if diameter > 0:
                radius = diameter / 2
                print("Circle radius:", round(radius, 2), "cm")
            else:
                print("Diameter must be positive.")

        elif choice == "3":
            radius = float(input("Enter compass opening (cm): "))

            if radius > 0:
                circumference = 2 * math.pi * radius
                print("Circle circumference:", round(circumference, 2), "cm")
            else:
                print("Radius must be positive.")

        elif choice == "4":
            radius = float(input("Enter circle radius (cm): "))
            angle = float(input("Enter central angle (degrees): "))

            if radius > 0 and 0 < angle <= 180:
                chord = 2 * radius * math.sin(math.radians(angle / 2))
                print("Chord length:", round(chord, 2), "cm")
            else:
                print("Invalid radius or angle.")

        elif choice == "5":
            radius = float(input("Enter compass opening (cm): "))
            angle = float(input("Enter arc angle (degrees): "))

            if radius > 0 and 0 < angle <= 360:
                arc = radius * math.radians(angle)
                print("Arc length:", round(arc, 2), "cm")
            else:
                print("Invalid radius or angle.")

        elif choice == "6":
            r1 = float(input("Enter first arc radius (cm): "))
            r2 = float(input("Enter second arc radius (cm): "))
            d = float(input("Enter distance between centres (cm): "))

            if r1 <= 0 or r2 <= 0 or d <= 0:
                print("All measurements must be positive.")

            elif abs(r1 - r2) < d < r1 + r2:
                x = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
                height = math.sqrt(max(0, r1 ** 2 - x ** 2))

                print("Two intersection points are possible.")
                print("Distance between intersection points:",
                      round(2 * height, 2), "cm")

            else:
                print("Two distinct intersection points are not possible.")

        elif choice == "7":
            length = float(input("Enter line segment length (cm): "))
            radius = float(input("Enter compass opening (cm): "))

            if length <= 0 or radius <= 0:
                print("Measurements must be positive.")

            elif radius <= length / 2:
                print("Increase compass opening beyond half the segment.")

            else:
                midpoint = length / 2
                height = math.sqrt(radius ** 2 - midpoint ** 2)

                print("Midpoint distance from either endpoint:",
                      round(midpoint, 2), "cm")
                print("Intersection height above segment:",
                      round(height, 2), "cm")
                print("Distance between arc intersections:",
                      round(2 * height, 2), "cm")
                print("Join both intersections to form the bisector.")

        elif choice == "8":
            r1 = float(input("Enter first compass opening (cm): "))
            r2 = float(input("Enter second compass opening (cm): "))
            d = float(input("Enter distance between centres (cm): "))

            if r1 <= 0 or r2 <= 0 or d < 0:
                print("Invalid measurements.")

            elif d == 0 and r1 == r2:
                print("The circles coincide.")

            elif math.isclose(d, r1 + r2) or math.isclose(d, abs(r1 - r2)):
                if d == 0:
                    print("Concentric circles do not intersect.")
                else:
                    print("One intersection point is possible.")

            elif abs(r1 - r2) < d < r1 + r2:
                print("Two intersection points are possible.")

            else:
                print("No intersection is possible.")

        elif choice == "9":
            print("Program exited.")
            break

        else:
            print("Invalid choice. Try again.")

compassconstructionmeasurement()