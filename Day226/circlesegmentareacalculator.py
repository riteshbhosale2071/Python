import math

def circlesegmentareacalculator():
    print("Circle Segment Area Calculator")
    print("1. Calculate Minor Segment Area")
    print("2. Calculate Major Segment Area")
    print("3. Calculate Both Segment Areas")

    choice = input("Enter your choice (1-3): ")

    if choice in ("1", "2", "3"):
        radius = float(input("Enter circle radius: "))
        angle = float(input("Enter central angle in degrees (0-360): "))

        if radius <= 0 or not 0 < angle < 360:
            print("Enter a positive radius and an angle between 0 and 360.")
            return

        theta = math.radians(angle)
        sector_area = (angle / 360) * math.pi * radius ** 2
        triangle_area = 0.5 * radius ** 2 * math.sin(theta)

        minor_area = sector_area - triangle_area
        major_area = math.pi * radius ** 2 - minor_area

        if choice == "1":
            print("Minor Segment Area =", round(minor_area, 2), "square units")
        elif choice == "2":
            print("Major Segment Area =", round(major_area, 2), "square units")
        else:
            print("Minor Segment Area =", round(minor_area, 2), "square units")
            print("Major Segment Area =", round(major_area, 2), "square units")

    else:
        print("Invalid choice.")

circlesegmentareacalculator()