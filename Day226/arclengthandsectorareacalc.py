import math

def arclengthandsectorareacalc():
    print("Arc Length and Sector Area Calculator")
    print("1. Calculate Arc Length")
    print("2. Calculate Sector Area")
    print("3. Calculate Both")

    choice = input("Enter your choice (1-3): ")

    if choice in ("1", "2", "3"):
        radius = float(input("Enter circle radius: "))
        angle = float(input("Enter central angle in degrees: "))

        if radius <= 0 or not 0 < angle <= 360:
            print("Enter a positive radius and an angle between 0 and 360.")
            return

        arc_length = (angle / 360) * 2 * math.pi * radius
        sector_area = (angle / 360) * math.pi * radius ** 2

        if choice == "1":
            print("Arc Length =", round(arc_length, 2), "units")
        elif choice == "2":
            print("Sector Area =", round(sector_area, 2), "square units")
        else:
            print("Arc Length =", round(arc_length, 2), "units")
            print("Sector Area =", round(sector_area, 2), "square units")

    else:
        print("Invalid choice.")

arclengthandsectorareacalc()