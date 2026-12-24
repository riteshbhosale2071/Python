import math

def circulartrackdistancecalculator():
    while True:
        print("\nCircular Track Distance Calculator")
        print("1. Calculate track circumference")
        print("2. Calculate distance covered in multiple laps")
        print("3. Calculate distance covered in partial laps")
        print("4. Calculate number of laps from distance")
        print("5. Calculate arc distance from angle")
        print("6. Calculate running time")
        print("7. Calculate radius from circumference")
        print("8. Compare distances on two circular tracks")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter track radius (m): "))

            if radius > 0:
                circumference = 2 * math.pi * radius
                print("Track circumference:", round(circumference, 2), "m")
            else:
                print("Radius must be positive.")

        elif choice == "2":
            radius = float(input("Enter track radius (m): "))
            laps = int(input("Enter number of laps: "))

            if radius > 0 and laps > 0:
                distance = 2 * math.pi * radius * laps
                print("Total distance:", round(distance, 2), "m")
            else:
                print("Radius and laps must be positive.")

        elif choice == "3":
            radius = float(input("Enter track radius (m): "))
            laps = float(input("Enter number of laps (e.g. 2.5): "))

            if radius > 0 and laps > 0:
                distance = 2 * math.pi * radius * laps
                print("Distance covered:", round(distance, 2), "m")
            else:
                print("Invalid input.")

        elif choice == "4":
            radius = float(input("Enter track radius (m): "))
            distance = float(input("Enter total distance (m): "))

            if radius > 0 and distance >= 0:
                laps = distance / (2 * math.pi * radius)
                print("Number of laps:", round(laps, 2))
                print("Complete laps:", int(laps))
            else:
                print("Invalid input.")

        elif choice == "5":
            radius = float(input("Enter track radius (m): "))
            angle = float(input("Enter central angle (degrees): "))

            if radius > 0 and 0 < angle <= 360:
                distance = (angle / 360) * 2 * math.pi * radius
                print("Arc distance:", round(distance, 2), "m")
            else:
                print("Invalid radius or angle.")

        elif choice == "6":
            radius = float(input("Enter track radius (m): "))
            laps = float(input("Enter number of laps: "))
            speed = float(input("Enter running speed (m/s): "))

            if radius > 0 and laps > 0 and speed > 0:
                distance = 2 * math.pi * radius * laps
                time = distance / speed
                print("Total distance:", round(distance, 2), "m")
                print("Time required:", round(time, 2), "seconds")
                print("Time in minutes:", round(time / 60, 2))
            else:
                print("All values must be positive.")

        elif choice == "7":
            circumference = float(input("Enter circumference (m): "))

            if circumference > 0:
                radius = circumference / (2 * math.pi)
                print("Track radius:", round(radius, 2), "m")
            else:
                print("Circumference must be positive.")

        elif choice == "8":
            r1 = float(input("Enter first track radius (m): "))
            r2 = float(input("Enter second track radius (m): "))

            if r1 > 0 and r2 > 0:
                d1 = 2 * math.pi * r1
                d2 = 2 * math.pi * r2

                print("First track distance:", round(d1, 2), "m")
                print("Second track distance:", round(d2, 2), "m")
                print("Distance difference:", round(abs(d1 - d2), 2), "m")

                if r1 > r2:
                    print("First track is longer.")
                elif r2 > r1:
                    print("Second track is longer.")
                else:
                    print("Both tracks have equal lengths.")
            else:
                print("Radii must be positive.")

        elif choice == "9":
            print("Program exited.")
            break

        else:
            print("Invalid choice. Try again.")

circulartrackdistancecalculator()