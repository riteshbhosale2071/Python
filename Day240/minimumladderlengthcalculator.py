import math

def minimumladderlengthcalculator():

    while True:
        print("\nMinimum Ladder Length Calculator :")
        print("1. Calculate ladder length using height and distance")
        print("2. Calculate ladder length using height and angle")
        print("3. Calculate ladder length using distance and angle")
        print("4. Calculate maximum reachable height")
        print("5. Calculate ladder angle")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                height = float(input("Enter wall height: "))
                distance = float(input("Enter distance from wall: "))

                if min(height, distance) <= 0:
                    print("Values must be positive.")
                    continue

                length = math.hypot(height, distance)
                print("Minimum ladder length =", round(length, 4))

            elif choice == "2":
                height = float(input("Enter required height: "))
                angle = float(input("Enter angle with ground in degrees: "))

                if height <= 0 or not 0 < angle < 90:
                    print("Enter positive height and an angle between 0 and 90.")
                    continue

                length = height / math.sin(math.radians(angle))
                print("Minimum ladder length =", round(length, 4))

            elif choice == "3":
                distance = float(input("Enter distance from wall: "))
                angle = float(input("Enter angle with ground in degrees: "))

                if distance <= 0 or not 0 < angle < 90:
                    print("Enter positive distance and an angle between 0 and 90.")
                    continue

                length = distance / math.cos(math.radians(angle))
                print("Ladder length =", round(length, 4))

            elif choice == "4":
                length = float(input("Enter ladder length: "))
                distance = float(input("Enter distance from wall: "))

                if distance <= 0 or length <= distance:
                    print("Ladder length must exceed the positive distance.")
                    continue

                height = math.sqrt(length**2 - distance**2)
                print("Reachable height =", round(height, 4))

            elif choice == "5":
                height = float(input("Enter reachable height: "))
                distance = float(input("Enter distance from wall: "))

                if min(height, distance) <= 0:
                    print("Values must be positive.")
                    continue

                angle = math.degrees(math.atan2(height, distance))
                print("Angle with ground =", round(angle, 4), "degrees")

            elif choice == "6":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

minimumladderlengthcalculator()