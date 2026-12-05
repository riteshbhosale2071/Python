def secanttangentanglecalculator():
    while True:
        print("Secant-Tangent Angle Calculator :")
        print("1. Calculate Exterior Angle")
        print("2. Find Difference Between Arcs")
        print("3. Find Major Arc")
        print("4. Find Minor Arc")
        print("5. Verify Secant-Tangent Angle Theorem")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            major = float(input("Enter major intercepted arc measure: "))
            minor = float(input("Enter minor intercepted arc measure: "))

            if major < 0 or minor < 0 or major > 360 or minor > 360 or major < minor:
                print("Enter valid arc measures.")
            else:
                angle = (major - minor) / 2
                print("Exterior angle:", round(angle, 2), "degrees")

        elif choice == "2":
            major = float(input("Enter major arc measure: "))
            minor = float(input("Enter minor arc measure: "))

            if major < 0 or minor < 0 or major > 360 or minor > 360 or major < minor:
                print("Enter valid arc measures.")
            else:
                difference = major - minor
                print("Difference between arcs:", round(difference, 2), "degrees")
                print("Exterior angle:", round(difference / 2, 2), "degrees")

        elif choice == "3":
            angle = float(input("Enter exterior angle: "))
            minor = float(input("Enter minor arc measure: "))

            if angle < 0 or angle > 180 or minor < 0 or minor > 360:
                print("Enter valid values.")
            else:
                major = 2 * angle + minor

                if major > 360:
                    print("Calculated major arc exceeds 360 degrees.")
                else:
                    print("Major arc measure:", round(major, 2), "degrees")

        elif choice == "4":
            angle = float(input("Enter exterior angle: "))
            major = float(input("Enter major arc measure: "))

            if angle < 0 or angle > 180 or major < 0 or major > 360:
                print("Enter valid values.")
            else:
                minor = major - 2 * angle

                if minor < 0:
                    print("Invalid values. Minor arc cannot be negative.")
                else:
                    print("Minor arc measure:", round(minor, 2), "degrees")

        elif choice == "5":
            angle = float(input("Enter given exterior angle: "))
            major = float(input("Enter major intercepted arc: "))
            minor = float(input("Enter minor intercepted arc: "))

            if angle < 0 or angle > 180 or major < minor or minor < 0 or major > 360:
                print("Enter valid values.")
            else:
                expected = (major - minor) / 2

                print("Given exterior angle:", angle, "degrees")
                print("Expected exterior angle:", round(expected, 2), "degrees")

                if abs(angle - expected) < 0.000001:
                    print("Secant-Tangent Angle Theorem is verified.")
                else:
                    print("Secant-Tangent Angle Theorem is not verified.")

        elif choice == "6":
            print("Exiting Secant-Tangent Angle Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

secanttangentanglecalculator()