import math

def trianglesimilaritycoordinatescaling():
    while True:
        print("\nTriangle Similarity Coordinate Scaling")
        print("1. Scale triangle coordinates")
        print("2. Calculate original triangle side lengths")
        print("3. Calculate scaled triangle side lengths")
        print("4. Compare original and scaled perimeters")
        print("5. Compare original and scaled areas")
        print("6. Find scale factor from corresponding sides")
        print("7. Find scale factor from areas")
        print("8. Scale triangle about a given centre")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "8"]:
            x1 = float(input("Enter A x-coordinate: "))
            y1 = float(input("Enter A y-coordinate: "))
            x2 = float(input("Enter B x-coordinate: "))
            y2 = float(input("Enter B y-coordinate: "))
            x3 = float(input("Enter C x-coordinate: "))
            y3 = float(input("Enter C y-coordinate: "))

            area = abs(x1 * (y2 - y3) +
                       x2 * (y3 - y1) +
                       x3 * (y1 - y2)) / 2

            if math.isclose(area, 0, abs_tol=1e-9):
                print("Invalid triangle. Points must not be collinear.")
                continue

            a = math.hypot(x2 - x1, y2 - y1)
            b = math.hypot(x3 - x2, y3 - y2)
            c = math.hypot(x1 - x3, y1 - y3)

            if choice == "2":
                print("Side AB:", round(a, 2))
                print("Side BC:", round(b, 2))
                print("Side CA:", round(c, 2))
                continue

            k = float(input("Enter positive scale factor: "))

            if k <= 0:
                print("Scale factor must be positive.")
                continue

            if choice in ["1", "8"]:
                h, j = 0, 0

                if choice == "8":
                    h = float(input("Enter centre x-coordinate: "))
                    j = float(input("Enter centre y-coordinate: "))

                A = (h + k * (x1 - h), j + k * (y1 - j))
                B = (h + k * (x2 - h), j + k * (y2 - j))
                C = (h + k * (x3 - h), j + k * (y3 - j))

                print("Scaled A:", tuple(round(v, 2) for v in A))
                print("Scaled B:", tuple(round(v, 2) for v in B))
                print("Scaled C:", tuple(round(v, 2) for v in C))

            elif choice == "3":
                print("Scaled side AB:", round(a * k, 2))
                print("Scaled side BC:", round(b * k, 2))
                print("Scaled side CA:", round(c * k, 2))

            elif choice == "4":
                perimeter = a + b + c
                print("Original perimeter:", round(perimeter, 2))
                print("Scaled perimeter:", round(perimeter * k, 2))

            elif choice == "5":
                print("Original area:", round(area, 2))
                print("Scaled area:", round(area * k ** 2, 2))

        elif choice == "6":
            original = float(input("Enter original side length: "))
            scaled = float(input("Enter corresponding scaled side: "))

            if original > 0 and scaled > 0:
                print("Scale factor:", round(scaled / original, 4))
            else:
                print("Side lengths must be positive.")

        elif choice == "7":
            original = float(input("Enter original triangle area: "))
            scaled = float(input("Enter scaled triangle area: "))

            if original > 0 and scaled > 0:
                k = math.sqrt(scaled / original)
                print("Scale factor:", round(k, 4))
            else:
                print("Areas must be positive.")

        elif choice == "9":
            print("Program exited.")
            break

        else:
            print("Invalid choice. Try again.")

trianglesimilaritycoordinatescaling()