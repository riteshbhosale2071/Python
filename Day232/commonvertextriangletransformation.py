def commonvertextriangletransformation():
    import math

    while True:
        print("Common Vertex Triangle Transformation :")
        print("1. Generate Triangle Coordinates")
        print("2. Apply Scaling Transformation")
        print("3. Apply Rotation Transformation")
        print("4. Apply Translation Transformation")
        print("5. Apply Reflection Transformation")
        print("6. Calculate Triangle Area")
        print("7. Verify Common Vertex")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x = float(input("Enter common vertex X-coordinate: "))
            y = float(input("Enter common vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))

            print("Triangle coordinates:")
            print("A:", (x, y))
            print("B:", (x2, y2))
            print("C:", (x3, y3))

        elif choice == "2":
            x = float(input("Enter common vertex X-coordinate: "))
            y = float(input("Enter common vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))
            k = float(input("Enter scaling factor: "))

            if k <= 0:
                print("Scaling factor must be positive.")
            else:
                new_x2 = x + k * (x2 - x)
                new_y2 = y + k * (y2 - y)
                new_x3 = x + k * (x3 - x)
                new_y3 = y + k * (y3 - y)

                print("Transformed triangle coordinates:")
                print("A:", (x, y))
                print("B:", (round(new_x2, 2), round(new_y2, 2)))
                print("C:", (round(new_x3, 2), round(new_y3, 2)))

        elif choice == "3":
            x = float(input("Enter common vertex X-coordinate: "))
            y = float(input("Enter common vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))
            angle = float(input("Enter rotation angle in degrees: "))

            rad = math.radians(angle)

            new_x2 = x + (x2 - x) * math.cos(rad) - (y2 - y) * math.sin(rad)
            new_y2 = y + (x2 - x) * math.sin(rad) + (y2 - y) * math.cos(rad)
            new_x3 = x + (x3 - x) * math.cos(rad) - (y3 - y) * math.sin(rad)
            new_y3 = y + (x3 - x) * math.sin(rad) + (y3 - y) * math.cos(rad)

            print("Rotated triangle coordinates:")
            print("A:", (x, y))
            print("B:", (round(new_x2, 2), round(new_y2, 2)))
            print("C:", (round(new_x3, 2), round(new_y3, 2)))

        elif choice == "4":
            x = float(input("Enter common vertex X-coordinate: "))
            y = float(input("Enter common vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))
            dx = float(input("Enter translation along X-axis: "))
            dy = float(input("Enter translation along Y-axis: "))

            print("Translated triangle coordinates:")
            print("A:", (x + dx, y + dy))
            print("B:", (x2 + dx, y2 + dy))
            print("C:", (x3 + dx, y3 + dy))

        elif choice == "5":
            x = float(input("Enter common vertex X-coordinate: "))
            y = float(input("Enter common vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))

            print("1. Reflection across X-axis")
            print("2. Reflection across Y-axis")
            print("3. Reflection across Origin")
            reflection = input("Enter reflection choice: ")

            if reflection == "1":
                print("Reflected coordinates:")
                print("A:", (x, -y))
                print("B:", (x2, -y2))
                print("C:", (x3, -y3))
            elif reflection == "2":
                print("Reflected coordinates:")
                print("A:", (-x, y))
                print("B:", (-x2, y2))
                print("C:", (-x3, y3))
            elif reflection == "3":
                print("Reflected coordinates:")
                print("A:", (-x, -y))
                print("B:", (-x2, -y2))
                print("C:", (-x3, -y3))
            else:
                print("Invalid reflection choice.")

        elif choice == "6":
            x1 = float(input("Enter common vertex X-coordinate: "))
            y1 = float(input("Enter common vertex Y-coordinate: "))
            x2 = float(input("Enter second vertex X-coordinate: "))
            y2 = float(input("Enter second vertex Y-coordinate: "))
            x3 = float(input("Enter third vertex X-coordinate: "))
            y3 = float(input("Enter third vertex Y-coordinate: "))

            area = abs(x1 * (y2 - y3) + x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            print("Triangle area:", round(area, 2))

            if area == 0:
                print("The vertices are collinear and do not form a triangle.")

        elif choice == "7":
            x1 = float(input("Enter first triangle common vertex X-coordinate: "))
            y1 = float(input("Enter first triangle common vertex Y-coordinate: "))
            x2 = float(input("Enter second triangle common vertex X-coordinate: "))
            y2 = float(input("Enter second triangle common vertex Y-coordinate: "))

            if math.isclose(x1, x2) and math.isclose(y1, y2):
                print("Both triangles have the same common vertex.")
            else:
                print("The triangles do not have the same common vertex.")

        elif choice == "8":
            print("Exiting Common Vertex Triangle Transformation.")
            break

        else:
            print("Invalid choice. Please try again.")

commonvertextriangletransformation()