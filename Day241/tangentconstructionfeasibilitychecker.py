import math

def tangentconstructionfeasibilitychecker():
    while True:
        print("\nTangent Construction Feasibility Checker")
        print("1. Check tangents from a point to a circle")
        print("2. Calculate tangent length")
        print("3. Find number of common tangents between two circles")
        print("4. Check direct common tangent feasibility")
        print("5. Check transverse common tangent feasibility")
        print("6. Find minimum distance for two tangents")
        print("7. Check tangent-radius perpendicularity")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2"]:
            radius = float(input("Enter circle radius: "))
            distance = float(input("Enter distance from centre to point: "))

            if radius <= 0 or distance < 0:
                print("Invalid radius or distance.")
                continue

            if math.isclose(distance, radius):
                print("One tangent is possible.")
                print("Point lies on the circle.")
                print("Tangent segment length: 0")

            elif distance > radius:
                print("Two tangents are possible.")

                if choice == "2":
                    length = math.sqrt(distance ** 2 - radius ** 2)
                    print("Length of each tangent:", round(length, 2))

            else:
                print("No tangent is possible.")
                print("Point lies inside the circle.")

        elif choice in ["3", "4", "5", "6"]:
            r1 = float(input("Enter first circle radius: "))
            r2 = float(input("Enter second circle radius: "))
            d = float(input("Enter distance between centres: "))

            if r1 <= 0 or r2 <= 0 or d < 0:
                print("Invalid input.")
                continue

            total = r1 + r2
            difference = abs(r1 - r2)

            if choice == "3":
                if d == 0 and r1 == r2:
                    print("Infinitely many common tangents.")
                elif math.isclose(d, total):
                    print("Three common tangents.")
                elif d > total:
                    print("Four common tangents.")
                elif math.isclose(d, difference):
                    print("One common tangent.")
                elif d < difference:
                    print("No common tangents.")
                else:
                    print("Two common tangents.")

            elif choice == "4":
                if d == 0 and r1 == r2:
                    print("Infinitely many direct common tangents.")
                elif math.isclose(d, difference):
                    print("One direct common tangent is possible.")
                elif d > difference:
                    print("Two direct common tangents are possible.")
                else:
                    print("Direct common tangents are not possible.")

            elif choice == "5":
                if math.isclose(d, total):
                    print("One transverse common tangent is possible.")
                elif d > total:
                    print("Two transverse common tangents are possible.")
                else:
                    print("Transverse common tangents are not possible.")

            elif choice == "6":
                print("Direct tangents require d >",
                      round(difference, 2))
                print("Transverse tangents require d >",
                      round(total, 2))

        elif choice == "7":
            radius = float(input("Enter circle radius: "))
            distance = float(input("Enter centre-to-point distance: "))
            angle = float(input("Enter angle between radius and tangent: "))

            if radius <= 0 or distance < 0 or not 0 <= angle <= 180:
                print("Invalid input.")
            elif not math.isclose(distance, radius):
                print("The given point is not on the circle.")
            elif math.isclose(angle, 90, abs_tol=0.001):
                print("Tangent construction is feasible.")
                print("Radius and tangent are perpendicular.")
            else:
                print("The line is not tangent at the given point.")

        elif choice == "8":
            print("Program exited.")
            break

        else:
            print("Invalid choice. Try again.")

tangentconstructionfeasibilitychecker()