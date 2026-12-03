import math

def ladderpositioncalculator():
    while True:
        print("Ladder Position Calculator :")
        print("1. Find ladder length using height and distance")
        print("2. Find height using ladder length and distance")
        print("3. Find distance from wall using ladder length and height")
        print("4. Find ladder angle with the ground")
        print("5. Find height and distance using ladder angle")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            height = float(input("Enter wall height reached: "))
            distance = float(input("Enter distance from wall: "))

            if height > 0 and distance > 0:
                ladder = math.sqrt(height**2 + distance**2)
                print("Required ladder length =", round(ladder, 2))
            else:
                print("Values must be positive.")

        elif choice == "2":
            ladder = float(input("Enter ladder length: "))
            distance = float(input("Enter distance from wall: "))

            if ladder > distance > 0:
                height = math.sqrt(ladder**2 - distance**2)
                print("Height reached =", round(height, 2))
            else:
                print("Invalid measurements.")

        elif choice == "3":
            ladder = float(input("Enter ladder length: "))
            height = float(input("Enter height reached: "))

            if ladder > height > 0:
                distance = math.sqrt(ladder**2 - height**2)
                print("Distance from wall =", round(distance, 2))
            else:
                print("Invalid measurements.")

        elif choice == "4":
            height = float(input("Enter height reached: "))
            distance = float(input("Enter distance from wall: "))

            if height > 0 and distance > 0:
                angle = math.degrees(math.atan(height / distance))
                print("Ladder angle with ground =", round(angle, 2), "degrees")
            else:
                print("Values must be positive.")

        elif choice == "5":
            ladder = float(input("Enter ladder length: "))
            angle = float(input("Enter angle with ground in degrees: "))

            if ladder > 0 and 0 < angle < 90:
                radians = math.radians(angle)
                height = ladder * math.sin(radians)
                distance = ladder * math.cos(radians)

                print("Height reached =", round(height, 2))
                print("Distance from wall =", round(distance, 2))
            else:
                print("Enter a positive ladder length and an angle between 0 and 90.")

        elif choice == "6":
            print("Exiting calculator.")
            break

        else:
            print("Invalid choice. Try again.")

ladderpositioncalculator()