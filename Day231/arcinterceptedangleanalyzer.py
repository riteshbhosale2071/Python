def arcinterceptedangleanalyzer():
    while True:
        print("Arc Intercepted Angle Analyzer :")
        print("1. Calculate Inscribed Angle")
        print("2. Calculate Central Angle")
        print("3. Find Arc Measure")
        print("4. Verify Inscribed Angle Theorem")
        print("5. Calculate Reflex Central Angle")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            arc = float(input("Enter intercepted arc measure in degrees: "))

            if arc <= 0 or arc > 360:
                print("Enter a valid arc measure.")
            else:
                angle = arc / 2
                print("Inscribed angle:", round(angle, 2), "degrees")

        elif choice == "2":
            arc = float(input("Enter intercepted arc measure in degrees: "))

            if arc <= 0 or arc > 360:
                print("Enter a valid arc measure.")
            else:
                angle = arc
                print("Central angle:", round(angle, 2), "degrees")

        elif choice == "3":
            angle = float(input("Enter inscribed angle in degrees: "))

            if angle <= 0 or angle > 180:
                print("Enter a valid inscribed angle.")
            else:
                arc = 2 * angle
                print("Intercepted arc measure:", round(arc, 2), "degrees")

        elif choice == "4":
            angle = float(input("Enter inscribed angle in degrees: "))
            arc = float(input("Enter intercepted arc measure in degrees: "))

            if angle <= 0 or angle > 180 or arc <= 0 or arc > 360:
                print("Enter valid angle and arc measures.")
            else:
                expected = arc / 2

                print("Given inscribed angle:", angle, "degrees")
                print("Expected inscribed angle:", round(expected, 2), "degrees")

                if abs(angle - expected) < 0.000001:
                    print("Inscribed Angle Theorem is verified.")
                else:
                    print("Inscribed Angle Theorem is not verified.")

        elif choice == "5":
            minor_arc = float(input("Enter minor arc measure in degrees: "))

            if minor_arc <= 0 or minor_arc >= 360:
                print("Enter a valid minor arc measure.")
            else:
                reflex_angle = 360 - minor_arc
                print("Reflex central angle:", round(reflex_angle, 2), "degrees")

        elif choice == "6":
            print("Exiting Arc Intercepted Angle Analyzer.")
            break

        else:
            print("Invalid choice. Please try again.")

arcinterceptedangleanalyzer()