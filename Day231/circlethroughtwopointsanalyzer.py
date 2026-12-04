import math

def circlethroughtwopointsanalyzer():
    while True:
        print("\nCircle Through Two Points Analyzer :")
        print("1. Find center and radius using two points and radius")
        print("2. Find radius using two points and center")
        print("3. Find diameter using two points as endpoints")
        print("4. Find circumference and area")
        print("5. Find possible circle centers using two points and radius")
        print("6. Verify whether two points lie on the same circle")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))
            radius = float(input("Enter circle radius: "))

            distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

            if radius > 0 and distance > 0 and distance <= 2*radius:
                midpoint_x = (x1+x2)/2
                midpoint_y = (y1+y2)/2
                offset = math.sqrt(radius**2 - (distance/2)**2)

                dx = (y2-y1)/distance
                dy = -(x2-x1)/distance

                center1 = (midpoint_x + offset*dx, midpoint_y + offset*dy)
                center2 = (midpoint_x - offset*dx, midpoint_y - offset*dy)

                print("Possible center 1 =", tuple(round(v, 2) for v in center1))
                print("Possible center 2 =", tuple(round(v, 2) for v in center2))
                print("Radius =", round(radius, 2))
            else:
                print("Invalid radius or points.")

        elif choice == "2":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))
            h = float(input("Enter center x-coordinate: "))
            k = float(input("Enter center y-coordinate: "))

            radius1 = math.sqrt((x1-h)**2 + (y1-k)**2)
            radius2 = math.sqrt((x2-h)**2 + (y2-k)**2)

            if math.isclose(radius1, radius2, rel_tol=1e-6):
                print("Radius =", round(radius1, 2))
                print("Both points lie on the same circle.")
            else:
                print("The given center does not form one circle through both points.")

        elif choice == "3":
            x1 = float(input("Enter first endpoint x-coordinate: "))
            y1 = float(input("Enter first endpoint y-coordinate: "))
            x2 = float(input("Enter second endpoint x-coordinate: "))
            y2 = float(input("Enter second endpoint y-coordinate: "))

            diameter = math.sqrt((x2-x1)**2 + (y2-y1)**2)
            radius = diameter / 2
            center_x = (x1+x2)/2
            center_y = (y1+y2)/2

            print("Diameter =", round(diameter, 2))
            print("Radius =", round(radius, 2))
            print("Center =", (round(center_x, 2), round(center_y, 2)))

        elif choice == "4":
            radius = float(input("Enter circle radius: "))

            if radius > 0:
                circumference = 2 * math.pi * radius
                area = math.pi * radius**2

                print("Circumference =", round(circumference, 2))
                print("Area =", round(area, 2))
            else:
                print("Radius must be positive.")

        elif choice == "5":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))
            radius = float(input("Enter circle radius: "))

            distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

            if radius > 0 and distance > 0 and distance <= 2*radius:
                midpoint_x = (x1+x2)/2
                midpoint_y = (y1+y2)/2
                offset = math.sqrt(radius**2 - (distance/2)**2)

                dx = (y2-y1)/distance
                dy = -(x2-x1)/distance

                center1 = (midpoint_x + offset*dx, midpoint_y + offset*dy)
                center2 = (midpoint_x - offset*dx, midpoint_y - offset*dy)

                print("First possible center =", tuple(round(v, 2) for v in center1))
                print("Second possible center =", tuple(round(v, 2) for v in center2))
            else:
                print("No valid circle exists for these measurements.")

        elif choice == "6":
            x1 = float(input("Enter first point x-coordinate: "))
            y1 = float(input("Enter first point y-coordinate: "))
            x2 = float(input("Enter second point x-coordinate: "))
            y2 = float(input("Enter second point y-coordinate: "))
            h = float(input("Enter circle center x-coordinate: "))
            k = float(input("Enter circle center y-coordinate: "))
            radius = float(input("Enter circle radius: "))

            if radius > 0:
                d1 = math.sqrt((x1-h)**2 + (y1-k)**2)
                d2 = math.sqrt((x2-h)**2 + (y2-k)**2)

                if math.isclose(d1, radius, rel_tol=1e-6) and math.isclose(d2, radius, rel_tol=1e-6):
                    print("Both points lie on the given circle.")
                else:
                    print("Both points do not lie on the given circle.")
            else:
                print("Radius must be positive.")

        elif choice == "7":
            print("Exiting analyzer.")
            break

        else:
            print("Invalid choice. Try again.")

circlethroughtwopointsanalyzer()