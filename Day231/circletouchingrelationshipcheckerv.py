import math

def circletouchingrelationshipchecker():
    while True:
        print("Circle Touching Relationship Checker :")
        print("1. Check whether two circles touch externally")
        print("2. Check whether two circles touch internally")
        print("3. Check whether two circles intersect")
        print("4. Check whether two circles are separate")
        print("5. Find distance between circle centers")
        print("6. Find required radius for external touching")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter first circle center x-coordinate: "))
            y1 = float(input("Enter first circle center y-coordinate: "))
            r1 = float(input("Enter first circle radius: "))
            x2 = float(input("Enter second circle center x-coordinate: "))
            y2 = float(input("Enter second circle center y-coordinate: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 > 0 and r2 > 0:
                distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

                if math.isclose(distance, r1+r2, rel_tol=1e-6):
                    print("The circles touch externally.")
                else:
                    print("The circles do not touch externally.")
            else:
                print("Radii must be positive.")

        elif choice == "2":
            x1 = float(input("Enter first circle center x-coordinate: "))
            y1 = float(input("Enter first circle center y-coordinate: "))
            r1 = float(input("Enter first circle radius: "))
            x2 = float(input("Enter second circle center x-coordinate: "))
            y2 = float(input("Enter second circle center y-coordinate: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 > 0 and r2 > 0:
                distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

                if math.isclose(distance, abs(r1-r2), rel_tol=1e-6):
                    print("The circles touch internally.")
                else:
                    print("The circles do not touch internally.")
            else:
                print("Radii must be positive.")

        elif choice == "3":
            x1 = float(input("Enter first circle center x-coordinate: "))
            y1 = float(input("Enter first circle center y-coordinate: "))
            r1 = float(input("Enter first circle radius: "))
            x2 = float(input("Enter second circle center x-coordinate: "))
            y2 = float(input("Enter second circle center y-coordinate: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 > 0 and r2 > 0:
                distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

                if abs(r1-r2) < distance < r1+r2:
                    print("The circles intersect at two points.")
                elif math.isclose(distance, r1+r2, rel_tol=1e-6):
                    print("The circles touch externally at one point.")
                elif math.isclose(distance, abs(r1-r2), rel_tol=1e-6):
                    print("The circles touch internally at one point.")
                else:
                    print("The circles do not intersect at two points.")
            else:
                print("Radii must be positive.")

        elif choice == "4":
            x1 = float(input("Enter first circle center x-coordinate: "))
            y1 = float(input("Enter first circle center y-coordinate: "))
            r1 = float(input("Enter first circle radius: "))
            x2 = float(input("Enter second circle center x-coordinate: "))
            y2 = float(input("Enter second circle center y-coordinate: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 > 0 and r2 > 0:
                distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

                if distance > r1+r2:
                    print("The circles are separate and do not touch.")
                elif distance < abs(r1-r2):
                    print("One circle lies completely inside the other without touching.")
                elif math.isclose(distance, 0, abs_tol=1e-9) and math.isclose(r1, r2, rel_tol=1e-6):
                    print("The circles are identical.")
                else:
                    print("The circles are not completely separate.")
            else:
                print("Radii must be positive.")

        elif choice == "5":
            x1 = float(input("Enter first circle center x-coordinate: "))
            y1 = float(input("Enter first circle center y-coordinate: "))
            x2 = float(input("Enter second circle center x-coordinate: "))
            y2 = float(input("Enter second circle center y-coordinate: "))

            distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
            print("Distance between centers =", round(distance, 2))

        elif choice == "6":
            r1 = float(input("Enter first circle radius: "))
            r2 = float(input("Enter second circle radius: "))

            if r1 > 0 and r2 > 0:
                required_distance = r1+r2
                print("Required center distance for external touching =", round(required_distance, 2))
            else:
                print("Radii must be positive.")

        elif choice == "7":
            print("Exiting checker.")
            break

        else:
            print("Invalid choice. Try again.")

circletouchingrelationshipchecker()