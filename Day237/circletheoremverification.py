import math

def circletheoremverification():

    while True:
        print("\nCircle Theorem Verification Engine")
        print("1. Verify Angle at Centre Theorem")
        print("2. Verify Angle in a Semicircle")
        print("3. Verify Angles in the Same Segment")
        print("4. Verify Cyclic Quadrilateral Theorem")
        print("5. Verify Tangent Radius Theorem")
        print("6. Verify Intersecting Chords Theorem")
        print("7. Verify Tangent-Secant Theorem")
        print("8. Verify Two Tangents Theorem")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            centre = float(input("Enter angle at centre: "))
            circumference = float(input("Enter angle at circumference: "))

            if 0 < centre <= 360 and 0 < circumference <= 180:
                if math.isclose(centre, 2 * circumference, rel_tol=1e-6):
                    print("Angle at Centre Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Enter valid angles.")

        elif choice == "2":
            angle = float(input("Enter angle in the semicircle: "))

            if 0 < angle <= 180:
                if math.isclose(angle, 90, abs_tol=1e-6):
                    print("Angle in a Semicircle Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Enter a valid angle.")

        elif choice == "3":
            angle1 = float(input("Enter first angle: "))
            angle2 = float(input("Enter second angle: "))

            if 0 < angle1 < 180 and 0 < angle2 < 180:
                if math.isclose(angle1, angle2, rel_tol=1e-6):
                    print("Angles in the Same Segment Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Enter valid angles.")

        elif choice == "4":
            angle1 = float(input("Enter first angle: "))
            angle2 = float(input("Enter opposite angle: "))

            if 0 < angle1 < 180 and 0 < angle2 < 180:
                if math.isclose(angle1 + angle2, 180, abs_tol=1e-6):
                    print("Cyclic Quadrilateral Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Enter valid angles.")

        elif choice == "5":
            angle = float(input("Enter angle between radius and tangent: "))

            if 0 <= angle <= 180:
                if math.isclose(angle, 90, abs_tol=1e-6):
                    print("Tangent Radius Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Enter a valid angle.")

        elif choice == "6":
            a = float(input("Enter first segment of chord 1: "))
            b = float(input("Enter second segment of chord 1: "))
            c = float(input("Enter first segment of chord 2: "))
            d = float(input("Enter second segment of chord 2: "))

            if min(a, b, c, d) > 0:
                product1 = a * b
                product2 = c * d

                print("First Product =", product1)
                print("Second Product =", product2)

                if math.isclose(product1, product2, rel_tol=1e-6):
                    print("Intersecting Chords Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("All segment lengths must be positive.")

        elif choice == "7":
            tangent = float(input("Enter tangent length: "))
            external = float(input("Enter external secant segment: "))
            whole = float(input("Enter whole secant length: "))

            if tangent > 0 and external > 0 and whole >= external:
                product = external * whole
                square = tangent ** 2

                print("Tangent Square =", square)
                print("Secant Product =", product)

                if math.isclose(square, product, rel_tol=1e-6):
                    print("Tangent-Secant Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Enter valid positive lengths.")

        elif choice == "8":
            tangent1 = float(input("Enter first tangent length: "))
            tangent2 = float(input("Enter second tangent length: "))

            if tangent1 > 0 and tangent2 > 0:
                if math.isclose(tangent1, tangent2, rel_tol=1e-6):
                    print("Two Tangents Theorem is verified.")
                else:
                    print("The theorem is not satisfied.")
            else:
                print("Tangent lengths must be positive.")

        elif choice == "9":
            print("Exiting Circle Theorem Verification Engine.")
            break

        else:
            print("Invalid choice. Please try again.")

circletheoremverification()