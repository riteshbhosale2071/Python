import math

def circlethroughthreepointsfinder():
    while True:
        print("Circle Through Three Points Finder :")
        print("1. Find circle center and radius")
        print("2. Find circle equation")
        print("3. Find circumference and area")
        print("4. Check whether three points are collinear")
        print("5. Verify whether a point lies on the circle")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            determinant = 2 * (x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))

            if math.isclose(determinant, 0, abs_tol=1e-9):
                print("The three points are collinear. No unique circle exists.")
            else:
                u1 = x1**2 + y1**2
                u2 = x2**2 + y2**2
                u3 = x3**2 + y3**2

                h = (u1*(y2-y3) + u2*(y3-y1) + u3*(y1-y2)) / determinant
                k = (u1*(x3-x2) + u2*(x1-x3) + u3*(x2-x1)) / determinant

                radius = math.sqrt((x1-h)**2 + (y1-k)**2)

                print("Circle center =", (round(h, 2), round(k, 2)))
                print("Radius =", round(radius, 2))

        elif choice == "2":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            determinant = 2 * (x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))

            if math.isclose(determinant, 0, abs_tol=1e-9):
                print("The three points are collinear. No unique circle exists.")
            else:
                u1 = x1**2 + y1**2
                u2 = x2**2 + y2**2
                u3 = x3**2 + y3**2

                h = (u1*(y2-y3) + u2*(y3-y1) + u3*(y1-y2)) / determinant
                k = (u1*(x3-x2) + u2*(x1-x3) + u3*(x2-x1)) / determinant

                radius_squared = (x1-h)**2 + (y1-k)**2

                print("Circle equation:")
                print(f"(x - {h:.2f})^2 + (y - {k:.2f})^2 = {radius_squared:.2f}")

        elif choice == "3":
            radius = float(input("Enter circle radius: "))

            if radius > 0:
                circumference = 2 * math.pi * radius
                area = math.pi * radius**2

                print("Circumference =", round(circumference, 2))
                print("Area =", round(area, 2))
            else:
                print("Radius must be positive.")

        elif choice == "4":
            x1 = float(input("Enter x1: "))
            y1 = float(input("Enter y1: "))
            x2 = float(input("Enter x2: "))
            y2 = float(input("Enter y2: "))
            x3 = float(input("Enter x3: "))
            y3 = float(input("Enter y3: "))

            area = abs(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2)) / 2

            if math.isclose(area, 0, abs_tol=1e-9):
                print("The three points are collinear.")
            else:
                print("The three points are not collinear.")
                print("A unique circle can pass through them.")

        elif choice == "5":
            h = float(input("Enter circle center x-coordinate: "))
            k = float(input("Enter circle center y-coordinate: "))
            radius = float(input("Enter circle radius: "))
            x = float(input("Enter point x-coordinate: "))
            y = float(input("Enter point y-coordinate: "))

            if radius > 0:
                distance_squared = (x-h)**2 + (y-k)**2

                if math.isclose(distance_squared, radius**2, rel_tol=1e-6):
                    print("The point lies on the circle.")
                else:
                    print("The point does not lie on the circle.")
            else:
                print("Radius must be positive.")

        elif choice == "6":
            print("Exiting finder.")
            break

        else:
            print("Invalid choice. Try again.")

circlethroughthreepointsfinder()