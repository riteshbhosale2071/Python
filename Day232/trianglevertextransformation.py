import math

def trianglevertextransformation():

    while True:
        print("Triangle Vertex Transformation Simulator :")
        print("1. Generate Triangle Coordinates")
        print("2. Apply Scaling Transformation")
        print("3. Apply Rotation Transformation")
        print("4. Apply Translation Transformation")
        print("5. Apply Reflection Transformation")
        print("6. Calculate Triangle Area")
        print("7. Calculate Triangle Perimeter")
        print("8. Verify Triangle Vertices")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))

            print("Triangle coordinates:")
            print("A:", (x1, y1))
            print("B:", (x2, y2))
            print("C:", (x3, y3))

        elif choice == "2":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))
            k = float(input("Enter scaling factor: "))

            if k <= 0:
                print("Scaling factor must be positive.")
            else:
                new_x1 = x1 * k
                new_y1 = y1 * k
                new_x2 = x2 * k
                new_y2 = y2 * k
                new_x3 = x3 * k
                new_y3 = y3 * k

                print("Scaled triangle coordinates:")
                print("A:", (round(new_x1, 2), round(new_y1, 2)))
                print("B:", (round(new_x2, 2), round(new_y2, 2)))
                print("C:", (round(new_x3, 2), round(new_y3, 2)))

        elif choice == "3":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))
            angle = float(input("Enter rotation angle in degrees: "))

            rad = math.radians(angle)

            new_x1 = x1 * math.cos(rad) - y1 * math.sin(rad)
            new_y1 = x1 * math.sin(rad) + y1 * math.cos(rad)
            new_x2 = x2 * math.cos(rad) - y2 * math.sin(rad)
            new_y2 = x2 * math.sin(rad) + y2 * math.cos(rad)
            new_x3 = x3 * math.cos(rad) - y3 * math.sin(rad)
            new_y3 = x3 * math.sin(rad) + y3 * math.cos(rad)

            print("Rotated triangle coordinates:")
            print("A:", (round(new_x1, 2), round(new_y1, 2)))
            print("B:", (round(new_x2, 2), round(new_y2, 2)))
            print("C:", (round(new_x3, 2), round(new_y3, 2)))

        elif choice == "4":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))
            dx = float(input("Enter translation along X-axis: "))
            dy = float(input("Enter translation along Y-axis: "))

            print("Translated triangle coordinates:")
            print("A:", (x1 + dx, y1 + dy))
            print("B:", (x2 + dx, y2 + dy))
            print("C:", (x3 + dx, y3 + dy))

        elif choice == "5":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))

            print("1. Reflection across X-axis")
            print("2. Reflection across Y-axis")
            print("3. Reflection across Origin")
            reflection = input("Enter reflection choice: ")

            if reflection == "1":
                print("Reflected triangle coordinates:")
                print("A:", (x1, -y1))
                print("B:", (x2, -y2))
                print("C:", (x3, -y3))
            elif reflection == "2":
                print("Reflected triangle coordinates:")
                print("A:", (-x1, y1))
                print("B:", (-x2, y2))
                print("C:", (-x3, y3))
            elif reflection == "3":
                print("Reflected triangle coordinates:")
                print("A:", (-x1, -y1))
                print("B:", (-x2, -y2))
                print("C:", (-x3, -y3))
            else:
                print("Invalid reflection choice.")

        elif choice == "6":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))

            area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            print("Triangle area:", round(area, 2))

            if area == 0:
                print("The vertices are collinear and do not form a triangle.")

        elif choice == "7":
            x1 = float(input("Enter vertex A X-coordinate: "))
            y1 = float(input("Enter vertex A Y-coordinate: "))
            x2 = float(input("Enter vertex B X-coordinate: "))
            y2 = float(input("Enter vertex B Y-coordinate: "))
            x3 = float(input("Enter vertex C X-coordinate: "))
            y3 = float(input("Enter vertex C Y-coordinate: "))

            side1 = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            side2 = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)
            side3 = math.sqrt((x1 - x3) ** 2 + (y1 - y3) ** 2)

            perimeter = side1 + side2 + side3

            print("Side AB:", round(side1, 2))
            print("Side BC:", round(side2, 2))
            print("Side CA:", round(side3, 2))
            print("Triangle perimeter:", round(perimeter, 2))

        elif choice == "8":
            x1 = float(input("Enter first vertex X-coordinate: "))
            y1 = float(input("Enter first vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))

            if (x1 == x2 and y1 == y2) or \
               (x2 == x3 and y2 == y3) or \
               (x1 == x3 and y1 == y3):
                print("Invalid triangle. Two vertices are identical.")
            else:
                area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                           x3 * (y1 - y2)) / 2

                if area == 0:
                    print("Invalid triangle. All vertices are collinear.")
                else:
                    print("The given vertices form a valid triangle.")

        elif choice == "9":
            print("Exiting Triangle Vertex Transformation Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")

trianglevertextransformation()