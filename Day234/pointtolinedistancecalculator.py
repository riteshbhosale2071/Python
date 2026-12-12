import math

def pointtolinedistancecalculator():

    while True:
        print("\nPoint-to-Line Distance Calculator:")
        print("1. Distance Using General Line Equation")
        print("2. Distance Using Two Points on a Line")
        print("3. Find Distance from Horizontal Line")
        print("4. Find Distance from Vertical Line")
        print("5. Check Whether Point Lies on Line")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))
            c = float(input("Enter coefficient c: "))

            denominator = math.sqrt(a ** 2 + b ** 2)

            if denominator == 0:
                print("Invalid line equation.")
            else:
                distance = abs(a * x + b * y + c) / denominator
                print("Distance from line:", round(distance, 4))

        elif choice == "2":
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))

            x1 = float(input("Enter first line point x1: "))
            y1 = float(input("Enter first line point y1: "))
            x2 = float(input("Enter second line point x2: "))
            y2 = float(input("Enter second line point y2: "))

            denominator = math.sqrt((y2 - y1) ** 2 + (x2 - x1) ** 2)

            if denominator == 0:
                print("Both line points are identical. Invalid line.")
            else:
                distance = abs((y2 - y1) * x - (x2 - x1) * y +
                               x2 * y1 - y2 * x1) / denominator
                print("Distance from line:", round(distance, 4))

        elif choice == "3":
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))
            k = float(input("Enter horizontal line equation y = k: "))

            distance = abs(y - k)
            print("Distance from horizontal line:", round(distance, 4))

        elif choice == "4":
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))
            k = float(input("Enter vertical line equation x = k: "))

            distance = abs(x - k)
            print("Distance from vertical line:", round(distance, 4))

        elif choice == "5":
            x = float(input("Enter point x coordinate: "))
            y = float(input("Enter point y coordinate: "))
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))
            c = float(input("Enter coefficient c: "))

            if a == 0 and b == 0:
                print("Invalid line equation.")
            elif math.isclose(a * x + b * y + c, 0, abs_tol=1e-9):
                print("The point lies on the line.")
            else:
                print("The point does not lie on the line.")

        elif choice == "6":
            print("Exiting Point-to-Line Distance Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

pointtolinedistancecalculator()