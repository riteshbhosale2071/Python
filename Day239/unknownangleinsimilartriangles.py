import math

def unknownangleinsimilartriangles():

    while True:
        print("\nUnknown Angle in Similar Triangles")
        print("1. Find Unknown Corresponding Angle")
        print("2. Find Third Angle of First Triangle")
        print("3. Find Third Angle of Second Triangle")
        print("4. Compare Corresponding Angles")
        print("5. Verify Triangle Similarity by Angles")
        print("6. Calculate Unknown Angle Using Angle Difference")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            angle = float(input("Enter known angle in first triangle: "))

            if 0 < angle < 180:
                print("Corresponding angle in similar triangle:", angle, "degrees")
            else:
                print("Angle must be between 0 and 180 degrees.")

        elif choice == "2":
            a = float(input("Enter first angle: "))
            b = float(input("Enter second angle: "))

            if a > 0 and b > 0 and a + b < 180:
                c = 180 - (a + b)
                print("Unknown Third Angle:", c, "degrees")
            else:
                print("Invalid angles. Their sum must be less than 180 degrees.")

        elif choice == "3":
            a = float(input("Enter first angle: "))
            b = float(input("Enter second angle: "))

            if a > 0 and b > 0 and a + b < 180:
                c = 180 - (a + b)
                print("Unknown Third Angle:", c, "degrees")
            else:
                print("Invalid angles. Their sum must be less than 180 degrees.")

        elif choice == "4":
            angle1 = float(input("Enter angle in first triangle: "))
            angle2 = float(input("Enter corresponding angle in second triangle: "))

            if 0 < angle1 < 180 and 0 < angle2 < 180:
                if math.isclose(angle1, angle2, abs_tol=0.000001):
                    print("Corresponding angles are equal.")
                else:
                    print("Corresponding angles are not equal.")
            else:
                print("Angles must be between 0 and 180 degrees.")

        elif choice == "5":
            a1 = float(input("Enter first angle of triangle 1: "))
            a2 = float(input("Enter second angle of triangle 1: "))
            b1 = float(input("Enter first angle of triangle 2: "))
            b2 = float(input("Enter second angle of triangle 2: "))

            if (a1 > 0 and a2 > 0 and b1 > 0 and b2 > 0
                    and a1 + a2 < 180 and b1 + b2 < 180):

                a3 = 180 - a1 - a2
                b3 = 180 - b1 - b2

                print("Third angle of triangle 1:", a3)
                print("Third angle of triangle 2:", b3)

                if (math.isclose(a1, b1, abs_tol=0.000001)
                        and math.isclose(a2, b2, abs_tol=0.000001)):
                    print("Triangles are similar by AA.")
                else:
                    print("Triangles are not similar by the given corresponding angles.")

            else:
                print("Invalid angles. Each triangle must have a sum of 180 degrees.")

        elif choice == "6":
            angle = float(input("Enter known angle: "))
            difference = float(input("Enter angle difference: "))
            operation = input("Enter A to add or S to subtract: ").upper()

            if 0 < angle < 180 and difference >= 0:
                if operation == "A":
                    unknown = angle + difference
                elif operation == "S":
                    unknown = angle - difference
                else:
                    print("Invalid operation.")
                    continue

                if 0 < unknown < 180:
                    print("Unknown Angle:", unknown, "degrees")
                else:
                    print("Calculated angle is not valid.")
            else:
                print("Enter a valid angle and non-negative difference.")

        elif choice == "N":
            print("Exiting Unknown Angle in Similar Triangles.")
            break

        else:
            print("Invalid choice. Please try again.")

unknownangleinsimilartriangles()