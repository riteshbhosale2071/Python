import math

def coordinatetriangleangle():

    while True:
        print("\nCoordinate Triangle Angle Calculator")
        print("1. Calculate All Three Angles")
        print("2. Calculate Angle at Vertex A")
        print("3. Calculate Angle at Vertex B")
        print("4. Calculate Angle at Vertex C")
        print("5. Classify Triangle Based on Angles")
        print("6. Verify Triangle Angle Sum")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "7":
            print("Exiting Coordinate Triangle Angle Calculator.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6"]:
            x1 = float(input("Enter x-coordinate of A: "))
            y1 = float(input("Enter y-coordinate of A: "))
            x2 = float(input("Enter x-coordinate of B: "))
            y2 = float(input("Enter y-coordinate of B: "))
            x3 = float(input("Enter x-coordinate of C: "))
            y3 = float(input("Enter y-coordinate of C: "))

            a = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)
            b = math.sqrt((x3 - x1) ** 2 + (y3 - y1) ** 2)
            c = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

            area = abs(
                x1 * (y2 - y3) +
                x2 * (y3 - y1) +
                x3 * (y1 - y2)
            ) / 2

            if a == 0 or b == 0 or c == 0 or area == 0:
                print("Invalid triangle. Points must be distinct and non-collinear.")
                continue

            cos_a = (b ** 2 + c ** 2 - a ** 2) / (2 * b * c)
            cos_b = (a ** 2 + c ** 2 - b ** 2) / (2 * a * c)
            cos_c = (a ** 2 + b ** 2 - c ** 2) / (2 * a * b)

            angle_a = math.degrees(math.acos(max(-1, min(1, cos_a))))
            angle_b = math.degrees(math.acos(max(-1, min(1, cos_b))))
            angle_c = math.degrees(math.acos(max(-1, min(1, cos_c))))

            if choice == "1":
                print("Angle A:", round(angle_a, 2), "degrees")
                print("Angle B:", round(angle_b, 2), "degrees")
                print("Angle C:", round(angle_c, 2), "degrees")

            elif choice == "2":
                print("Angle at Vertex A:", round(angle_a, 2), "degrees")

            elif choice == "3":
                print("Angle at Vertex B:", round(angle_b, 2), "degrees")

            elif choice == "4":
                print("Angle at Vertex C:", round(angle_c, 2), "degrees")

            elif choice == "5":
                largest_angle = max(angle_a, angle_b, angle_c)

                if math.isclose(largest_angle, 90, abs_tol=1e-6):
                    print("Triangle Type: Right-Angled Triangle")

                elif largest_angle > 90:
                    print("Triangle Type: Obtuse-Angled Triangle")

                else:
                    print("Triangle Type: Acute-Angled Triangle")

            elif choice == "6":
                total = angle_a + angle_b + angle_c

                print("Angle A:", round(angle_a, 2), "degrees")
                print("Angle B:", round(angle_b, 2), "degrees")
                print("Angle C:", round(angle_c, 2), "degrees")
                print("Sum of Angles:", round(total, 2), "degrees")

                if math.isclose(total, 180, abs_tol=1e-6):
                    print("Triangle Angle Sum Property Verified!")
                else:
                    print("Triangle Angle Sum Property Not Verified.")

        else:
            print("Invalid choice. Please try again.")

coordinatetriangleangle()