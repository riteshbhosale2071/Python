import math

def equalsegmentdivisionalgorithm():

    while True:
        print("Equal Segment Division Algorithm :")
        print("1. Divide Line Segment into Equal Parts")
        print("2. Generate Division Point Coordinates")
        print("3. Calculate Length of Each Segment")
        print("4. Verify Equal Segment Division")
        print("5. Find a Specific Division Point")
        print("6. Calculate Distance Between Division Points")
        print("7. Display All Division Points")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))

            if n <= 0:
                print("Number of segments must be positive.")
            elif x1 == x2 and y1 == y2:
                print("Starting and ending points must be different.")
            else:
                print("Division points:")

                for i in range(n + 1):
                    x = x1 + (i / n) * (x2 - x1)
                    y = y1 + (i / n) * (y2 - y1)

                    print("Point", i, ":", (round(x, 2), round(y, 2)))

        elif choice == "2":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))

            if n <= 0:
                print("Number of segments must be positive.")
            elif x1 == x2 and y1 == y2:
                print("Starting and ending points must be different.")
            else:
                print("Generated division point coordinates:")

                for i in range(1, n):
                    x = x1 + (i / n) * (x2 - x1)
                    y = y1 + (i / n) * (y2 - y1)

                    print("Division point", i, ":",
                          (round(x, 2), round(y, 2)))

        elif choice == "3":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))

            if n <= 0:
                print("Number of segments must be positive.")
            else:
                total_length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
                segment_length = total_length / n

                print("Total line segment length:", round(total_length, 2))
                print("Length of each equal segment:",
                      round(segment_length, 2))

        elif choice == "4":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))

            if n <= 0:
                print("Number of segments must be positive.")
            else:
                total_length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
                segment_length = total_length / n

                print("Expected length of each segment:",
                      round(segment_length, 2))

                for i in range(n):
                    sx = x1 + (i / n) * (x2 - x1)
                    sy = y1 + (i / n) * (y2 - y1)
                    ex = x1 + ((i + 1) / n) * (x2 - x1)
                    ey = y1 + ((i + 1) / n) * (y2 - y1)

                    length = math.sqrt((ex - sx) ** 2 + (ey - sy) ** 2)

                    print("Segment", i + 1, "length:", round(length, 2))

                print("All segments are equally divided.")

        elif choice == "5":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))
            position = int(input("Enter division point number: "))

            if n <= 0:
                print("Number of segments must be positive.")
            elif position < 0 or position > n:
                print("Invalid division point number.")
            else:
                x = x1 + (position / n) * (x2 - x1)
                y = y1 + (position / n) * (y2 - y1)

                print("Division point coordinates:",
                      (round(x, 2), round(y, 2)))

        elif choice == "6":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))
            p1 = int(input("Enter first division point number: "))
            p2 = int(input("Enter second division point number: "))

            if n <= 0:
                print("Number of segments must be positive.")
            elif p1 < 0 or p1 > n or p2 < 0 or p2 > n:
                print("Invalid division point number.")
            else:
                px1 = x1 + (p1 / n) * (x2 - x1)
                py1 = y1 + (p1 / n) * (y2 - y1)

                px2 = x1 + (p2 / n) * (x2 - x1)
                py2 = y1 + (p2 / n) * (y2 - y1)

                distance = math.sqrt((px2 - px1) ** 2 +
                                     (py2 - py1) ** 2)

                print("Distance between division points:",
                      round(distance, 2))

        elif choice == "7":
            x1 = float(input("Enter starting point X-coordinate: "))
            y1 = float(input("Enter starting point Y-coordinate: "))
            x2 = float(input("Enter ending point X-coordinate: "))
            y2 = float(input("Enter ending point Y-coordinate: "))
            n = int(input("Enter number of equal segments: "))

            if n <= 0:
                print("Number of segments must be positive.")
            elif x1 == x2 and y1 == y2:
                print("Starting and ending points must be different.")
            else:
                print("All division points:")

                for i in range(n + 1):
                    x = x1 + (i / n) * (x2 - x1)
                    y = y1 + (i / n) * (y2 - y1)

                    print("Point", i, ":", (round(x, 2), round(y, 2)))

        elif choice == "8":
            print("Exiting Equal Segment Division Algorithm.")
            break

        else:
            print("Invalid choice. Please try again.")

equalsegmentdivisionalgorithm()