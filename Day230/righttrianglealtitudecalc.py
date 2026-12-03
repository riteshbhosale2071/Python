import math

def righttrianglealtitudecalc():
    while True:
        print("Right Triangle Altitude Calculator :")
        print("1. Find altitude using base and area")
        print("2. Find altitude using hypotenuse and one side")
        print("3. Find altitude to the hypotenuse")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            base = float(input("Enter base: "))
            area = float(input("Enter area: "))

            if base > 0 and area > 0:
                altitude = (2 * area) / base
                print("Altitude =", round(altitude, 2))
            else:
                print("Values must be positive.")

        elif choice == "2":
            hypotenuse = float(input("Enter hypotenuse: "))
            side = float(input("Enter one perpendicular side: "))

            if hypotenuse > side > 0:
                other_side = math.sqrt(hypotenuse**2 - side**2)
                print("Altitude (other side) =", round(other_side, 2))
            else:
                print("Invalid triangle measurements.")

        elif choice == "3":
            a = float(input("Enter first perpendicular side: "))
            b = float(input("Enter second perpendicular side: "))

            if a > 0 and b > 0:
                hypotenuse = math.sqrt(a**2 + b**2)
                altitude = (a * b) / hypotenuse
                print("Hypotenuse =", round(hypotenuse, 2))
                print("Altitude to hypotenuse =", round(altitude, 2))
            else:
                print("Sides must be positive.")

        elif choice == "4":
            print("Exiting calculator.")
            break

        else:
            print("Invalid choice. Try again.")

righttrianglealtitudecalc()