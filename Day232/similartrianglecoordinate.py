def similartrianglecoordinate():
    while True:
        print("Similar Triangle Coordinate :")
        print("1. Generate Similar Triangle Coordinates")
        print("2. Generate Triangle Using Scale Factor")
        print("3. Calculate Scale Factor")
        print("4. Verify Similar Triangles")
        print("5. Calculate Missing Corresponding Side")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Enter coordinates of original triangle:")
            x1 = float(input("Enter A X-coordinate: "))
            y1 = float(input("Enter A Y-coordinate: "))
            x2 = float(input("Enter B X-coordinate: "))
            y2 = float(input("Enter B Y-coordinate: "))
            x3 = float(input("Enter C X-coordinate: "))
            y3 = float(input("Enter C Y-coordinate: "))

            k = float(input("Enter scale factor: "))

            if k <= 0:
                print("Scale factor must be positive.")
            else:
                print("Similar triangle coordinates:")
                print("A':", (x1 * k, y1 * k))
                print("B':", (x2 * k, y2 * k))
                print("C':", (x3 * k, y3 * k))

        elif choice == "2":
            x1 = float(input("Enter original X-coordinate: "))
            y1 = float(input("Enter original Y-coordinate: "))
            k = float(input("Enter scale factor: "))
            x = float(input("Enter new X-coordinate of center: "))
            y = float(input("Enter new Y-coordinate of center: "))

            if k <= 0:
                print("Scale factor must be positive.")
            else:
                new_x = x + k * x1
                new_y = y + k * y1
                print("Scaled coordinate:", (round(new_x, 2), round(new_y, 2)))

        elif choice == "3":
            original = float(input("Enter original side length: "))
            similar = float(input("Enter corresponding similar side length: "))

            if original <= 0 or similar <= 0:
                print("Side lengths must be positive.")
            else:
                k = similar / original
                print("Scale factor:", round(k, 2))

        elif choice == "4":
            a1 = float(input("Enter first triangle side 1: "))
            b1 = float(input("Enter first triangle side 2: "))
            c1 = float(input("Enter first triangle side 3: "))

            a2 = float(input("Enter second triangle side 1: "))
            b2 = float(input("Enter second triangle side 2: "))
            c2 = float(input("Enter second triangle side 3: "))

            if min(a1, b1, c1, a2, b2, c2) <= 0:
                print("Side lengths must be positive.")
            elif (a1 + b1 <= c1 or a1 + c1 <= b1 or b1 + c1 <= a1 or
                  a2 + b2 <= c2 or a2 + c2 <= b2 or b2 + c2 <= a2):
                print("Invalid triangle side lengths.")
            else:
                ratios = [a2 / a1, b2 / b1, c2 / c1]

                print("Side ratios:", [round(r, 2) for r in ratios])

                if abs(ratios[0] - ratios[1]) < 0.000001 and abs(ratios[1] - ratios[2]) < 0.000001:
                    print("The triangles are similar.")
                else:
                    print("The triangles are not similar.")

        elif choice == "5":
            known1 = float(input("Enter first known corresponding side: "))
            known2 = float(input("Enter second known corresponding side: "))
            missing = float(input("Enter corresponding side in original triangle: "))

            if min(known1, known2, missing) <= 0:
                print("Side lengths must be positive.")
            else:
                scale = known2 / known1
                result = missing * scale
                print("Missing corresponding side:", round(result, 2))

        elif choice == "6":
            print("Exiting Similar Triangle Coordinate Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

similartrianglecoordinate()