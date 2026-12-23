import math

def altitudeprojectionanalyzer():
    

    while True:
        print("\nAltitude Projection Analyzer")
        print("1. Calculate Altitude to the Hypotenuse")
        print("2. Calculate Altitude Using Hypotenuse Segments")
        print("3. Calculate Hypotenuse Segments")
        print("4. Calculate Altitude Using One Segment")
        print("5. Calculate Triangle Area")
        print("6. Verify the Altitude Theorem")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                c = math.hypot(a, b)
                altitude = a * b / c
                print("Hypotenuse:", round(c, 2))
                print("Altitude:", round(altitude, 2))
            else:
                print("Sides must be positive.")

        elif choice == "2":
            p = float(input("Enter first hypotenuse segment: "))
            q = float(input("Enter second hypotenuse segment: "))

            if p > 0 and q > 0:
                altitude = math.sqrt(p * q)
                print("Hypotenuse:", round(p + q, 2))
                print("Altitude:", round(altitude, 2))
            else:
                print("Segments must be positive.")

        elif choice == "3":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                c = math.hypot(a, b)
                p = a ** 2 / c
                q = b ** 2 / c
                print("Hypotenuse:", round(c, 2))
                print("Projection of first side:", round(p, 2))
                print("Projection of second side:", round(q, 2))
            else:
                print("Sides must be positive.")

        elif choice == "4":
            c = float(input("Enter hypotenuse length: "))
            p = float(input("Enter one hypotenuse segment: "))

            if 0 < p < c:
                q = c - p
                altitude = math.sqrt(p * q)
                print("Other Segment:", round(q, 2))
                print("Altitude:", round(altitude, 2))
            else:
                print("Segment must be positive and shorter than the hypotenuse.")

        elif choice == "5":
            c = float(input("Enter hypotenuse length: "))
            altitude = float(input("Enter altitude to the hypotenuse: "))

            if c > 0 and 0 < altitude <= c / 2:
                area = 0.5 * c * altitude
                print("Triangle Area:", round(area, 2))
            else:
                print("Altitude must be positive and at most half the hypotenuse.")

        elif choice == "6":
            p = float(input("Enter first hypotenuse segment: "))
            q = float(input("Enter second hypotenuse segment: "))
            altitude = float(input("Enter measured altitude: "))

            if p > 0 and q > 0 and altitude > 0:
                expected = math.sqrt(p * q)
                print("Expected Altitude:", round(expected, 2))

                if math.isclose(altitude, expected, rel_tol=1e-4):
                    print("Altitude theorem verified.")
                else:
                    print("Altitude does not match the theorem.")
            else:
                print("Enter positive measurements.")

        elif choice == "7":
            print("Exiting Altitude Projection Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

altitudeprojectionanalyzer()