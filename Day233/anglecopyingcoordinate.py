import math

def anglecopyingcoordinate():

    while True:
        print("Angle Copying Coordinate :")
        print("1. Generate Two Rays")
        print("2. Calculate Original Angle")
        print("3. Copy Angle Using Coordinates")
        print("4. Calculate Angle Bisector")
        print("5. Verify Copied Angle")
        print("6. Convert Angle into Degrees and Minutes")
        print("7. Check Equal Angles")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter vertex X-coordinate: "))
            y1 = float(input("Enter vertex Y-coordinate: "))
            x2 = float(input("Enter first ray point X-coordinate: "))
            y2 = float(input("Enter first ray point Y-coordinate: "))
            x3 = float(input("Enter second ray point X-coordinate: "))
            y3 = float(input("Enter second ray point Y-coordinate: "))

            if (x1 == x2 and y1 == y2) or (x1 == x3 and y1 == y3):
                print("Invalid rays. Ray points must differ from the vertex.")
            else:
                print("Original angle coordinates:")
                print("Vertex:", (x1, y1))
                print("First ray point:", (x2, y2))
                print("Second ray point:", (x3, y3))

        elif choice == "2":
            x1 = float(input("Enter vertex X-coordinate: "))
            y1 = float(input("Enter vertex Y-coordinate: "))
            x2 = float(input("Enter first ray point X-coordinate: "))
            y2 = float(input("Enter first ray point Y-coordinate: "))
            x3 = float(input("Enter second ray point X-coordinate: "))
            y3 = float(input("Enter second ray point Y-coordinate: "))

            if (x1 == x2 and y1 == y2) or (x1 == x3 and y1 == y3):
                print("Invalid rays.")
            else:
                angle1 = math.atan2(y2 - y1, x2 - x1)
                angle2 = math.atan2(y3 - y1, x3 - x1)
                angle = abs(math.degrees(angle2 - angle1))
                angle = angle % 360

                if angle > 180:
                    angle = 360 - angle

                print("Original angle:", round(angle, 2), "degrees")

        elif choice == "3":
            x1 = float(input("Enter original vertex X-coordinate: "))
            y1 = float(input("Enter original vertex Y-coordinate: "))
            x2 = float(input("Enter first ray point X-coordinate: "))
            y2 = float(input("Enter first ray point Y-coordinate: "))
            x3 = float(input("Enter second ray point X-coordinate: "))
            y3 = float(input("Enter second ray point Y-coordinate: "))

            px = float(input("Enter new vertex X-coordinate: "))
            py = float(input("Enter new vertex Y-coordinate: "))

            if (x1 == x2 and y1 == y2) or (x1 == x3 and y1 == y3):
                print("Invalid original angle.")
            else:
                angle1 = math.atan2(y2 - y1, x2 - x1)
                angle2 = math.atan2(y3 - y1, x3 - x1)

                angle = (angle2 - angle1) % (2 * math.pi)

                if angle > math.pi:
                    angle = angle - 2 * math.pi

                new_angle1 = float(input("Enter new first ray direction in degrees: "))
                new_angle1 = math.radians(new_angle1)

                new_angle2 = new_angle1 + angle

                length1 = float(input("Enter first ray length: "))
                length2 = float(input("Enter second ray length: "))

                if length1 <= 0 or length2 <= 0:
                    print("Ray lengths must be positive.")
                else:
                    new_x1 = px + length1 * math.cos(new_angle1)
                    new_y1 = py + length1 * math.sin(new_angle1)
                    new_x2 = px + length2 * math.cos(new_angle2)
                    new_y2 = py + length2 * math.sin(new_angle2)

                    print("Copied angle coordinates:")
                    print("New vertex:", (px, py))
                    print("First ray point:", (round(new_x1, 2), round(new_y1, 2)))
                    print("Second ray point:", (round(new_x2, 2), round(new_y2, 2)))
                    print("Copied angle:", round(math.degrees(abs(angle)), 2), "degrees")

        elif choice == "4":
            x1 = float(input("Enter vertex X-coordinate: "))
            y1 = float(input("Enter vertex Y-coordinate: "))
            x2 = float(input("Enter first ray point X-coordinate: "))
            y2 = float(input("Enter first ray point Y-coordinate: "))
            x3 = float(input("Enter second ray point X-coordinate: "))
            y3 = float(input("Enter second ray point Y-coordinate: "))

            if (x1 == x2 and y1 == y2) or (x1 == x3 and y1 == y3):
                print("Invalid rays.")
            else:
                angle1 = math.atan2(y2 - y1, x2 - x1)
                angle2 = math.atan2(y3 - y1, x3 - x1)

                difference = (angle2 - angle1) % (2 * math.pi)

                if difference > math.pi:
                    difference = difference - 2 * math.pi

                bisector_angle = angle1 + difference / 2

                print("Angle bisector direction:",
                      round(math.degrees(bisector_angle) % 360, 2), "degrees")

        elif choice == "5":
            x1 = float(input("Enter original angle in degrees: "))
            x2 = float(input("Enter copied angle in degrees: "))

            if not (0 < x1 < 180 and 0 < x2 < 180):
                print("Angles must be greater than 0 and less than 180 degrees.")
            else:
                print("Original angle:", x1, "degrees")
                print("Copied angle:", x2, "degrees")

                if math.isclose(x1, x2, abs_tol=0.01):
                    print("The copied angle is equal to the original angle.")
                else:
                    print("The copied angle is not equal to the original angle.")

        elif choice == "6":
            angle = float(input("Enter angle in decimal degrees: "))

            if angle < 0 or angle > 180:
                print("Enter an angle between 0 and 180 degrees.")
            else:
                degrees = int(angle)
                minutes = (angle - degrees) * 60

                print("Angle:", degrees, "degrees and",
                      round(minutes, 2), "minutes")

        elif choice == "7":
            a1 = float(input("Enter first angle in degrees: "))
            a2 = float(input("Enter second angle in degrees: "))

            if not (0 <= a1 <= 180 and 0 <= a2 <= 180):
                print("Angles must be between 0 and 180 degrees.")
            elif math.isclose(a1, a2, abs_tol=0.01):
                print("Both angles are equal.")
            else:
                print("Both angles are not equal.")

        elif choice == "8":
            print("Exiting Angle Copying Coordinate Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

anglecopyingcoordinate()