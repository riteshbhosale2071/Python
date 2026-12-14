import math

def twoobservationpointsolver():

    while True:
        print("\nTwo Observation Point Solver:")
        print("1. Calculate Object Height")
        print("2. Calculate Distance from Nearer Observation Point")
        print("3. Calculate Distance from Farther Observation Point")
        print("4. Calculate Height with Observer Eye Level")
        print("5. Calculate Distance Between Observation Points")
        print("6. Compare Two Observation Angles")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            distance = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter first angle of elevation: "))
            angle2 = float(input("Enter second angle of elevation: "))

            if distance <= 0 or not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter valid distance and angles.")
            elif math.isclose(angle1, angle2):
                print("Angles must be different.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                if t1 > t2:
                    t1, t2 = t2, t1

                height = distance * t1 * t2 / (t2 - t1)

                print("Object Height:", round(height, 4))

        elif choice == "2":
            distance = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter smaller angle of elevation: "))
            angle2 = float(input("Enter larger angle of elevation: "))

            if distance <= 0 or not (0 < angle1 < angle2 < 90):
                print("Enter valid distance and increasing angles.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                near_distance = distance * t1 / (t2 - t1)

                print("Distance from Nearer Point:", round(near_distance, 4))

        elif choice == "3":
            distance = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter smaller angle of elevation: "))
            angle2 = float(input("Enter larger angle of elevation: "))

            if distance <= 0 or not (0 < angle1 < angle2 < 90):
                print("Enter valid distance and increasing angles.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                far_distance = distance * t2 / (t2 - t1)

                print("Distance from Farther Point:", round(far_distance, 4))

        elif choice == "4":
            distance = float(input("Enter distance between observation points: "))
            angle1 = float(input("Enter smaller angle of elevation: "))
            angle2 = float(input("Enter larger angle of elevation: "))
            eye_height = float(input("Enter observer eye height: "))

            if distance <= 0 or eye_height < 0:
                print("Enter valid distance and eye height.")
            elif not (0 < angle1 < angle2 < 90):
                print("Enter valid increasing angles.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                height = distance * t1 * t2 / (t2 - t1)
                total_height = height + eye_height

                print("Height Above Eye Level:", round(height, 4))
                print("Total Object Height:", round(total_height, 4))

        elif choice == "5":
            height = float(input("Enter object height above observer level: "))
            angle1 = float(input("Enter smaller angle of elevation: "))
            angle2 = float(input("Enter larger angle of elevation: "))

            if height <= 0 or not (0 < angle1 < angle2 < 90):
                print("Enter valid height and increasing angles.")
            else:
                t1 = math.tan(math.radians(angle1))
                t2 = math.tan(math.radians(angle2))

                distance = height * (1 / t1 - 1 / t2)

                print("Distance Between Observation Points:",
                      round(distance, 4))

        elif choice == "6":
            angle1 = float(input("Enter first observation angle: "))
            angle2 = float(input("Enter second observation angle: "))

            if not (0 < angle1 < 90 and 0 < angle2 < 90):
                print("Enter angles between 0 and 90 degrees.")
            else:
                difference = abs(angle1 - angle2)

                print("First Angle:", angle1, "degrees")
                print("Second Angle:", angle2, "degrees")
                print("Angle Difference:", round(difference, 4), "degrees")

                if angle1 > angle2:
                    print("First observation point is nearer to the object.")
                elif angle2 > angle1:
                    print("Second observation point is nearer to the object.")
                else:
                    print("Both observation angles are equal.")

        elif choice == "7":
            print("Exiting Two Observation Point Solver.")
            break

        else:
            print("Invalid choice. Please try again.")

twoobservationpointsolver()