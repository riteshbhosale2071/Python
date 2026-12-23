import math

def diagonalofanirregularrectangle():

    while True:
        print("\nDiagonal of an Irregular Rectangle ")
        print("1. Calculate diagonal of a rectangle")
        print("2. Calculate overall diagonal of two rectangles")
        print("3. Calculate bounding rectangle diagonal")
        print("4. Calculate diagonals of multiple rectangles")
        print("5. Find missing length using diagonal")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                length = float(input("Enter length: "))
                width = float(input("Enter width: "))

                if min(length, width) <= 0:
                    print("Dimensions must be positive.")
                    continue

                diagonal = math.sqrt(length**2 + width**2)
                print("Diagonal =", round(diagonal, 4))

            elif choice == "2":
                l1 = float(input("Enter first rectangle length: "))
                w1 = float(input("Enter first rectangle width: "))
                l2 = float(input("Enter second rectangle length: "))
                w2 = float(input("Enter second rectangle width: "))

                if min(l1, w1, l2, w2) <= 0:
                    print("Dimensions must be positive.")
                    continue

                # Rectangles placed side by side with aligned bottom edges
                total_length = l1 + l2
                total_width = max(w1, w2)

                diagonal = math.hypot(total_length, total_width)

                print("Bounding rectangle diagonal =", round(diagonal, 4))

            elif choice == "3":
                n = int(input("Enter number of rectangles: "))

                if n <= 0:
                    print("Enter a positive number of rectangles.")
                    continue

                x_min = float("inf")
                y_min = float("inf")
                x_max = float("-inf")
                y_max = float("-inf")

                for i in range(n):
                    print("\nRectangle", i + 1)
                    x = float(input("Enter bottom-left X coordinate: "))
                    y = float(input("Enter bottom-left Y coordinate: "))
                    length = float(input("Enter length: "))
                    width = float(input("Enter width: "))

                    if min(length, width) <= 0:
                        print("Dimensions must be positive.")
                        break

                    x_min = min(x_min, x)
                    y_min = min(y_min, y)
                    x_max = max(x_max, x + length)
                    y_max = max(y_max, y + width)

                else:
                    total_length = x_max - x_min
                    total_width = y_max - y_min
                    diagonal = math.hypot(total_length, total_width)

                    print("Bounding length =", round(total_length, 4))
                    print("Bounding width =", round(total_width, 4))
                    print("Bounding diagonal =", round(diagonal, 4))

            elif choice == "4":
                n = int(input("Enter number of rectangles: "))

                if n <= 0:
                    print("Enter a positive number.")
                    continue

                for i in range(n):
                    print("\nRectangle", i + 1)
                    length = float(input("Enter length: "))
                    width = float(input("Enter width: "))

                    if min(length, width) <= 0:
                        print("Dimensions must be positive.")
                        continue

                    diagonal = math.hypot(length, width)
                    print("Diagonal =", round(diagonal, 4))

            elif choice == "5":
                diagonal = float(input("Enter diagonal: "))
                width = float(input("Enter width: "))

                if width <= 0 or diagonal <= width:
                    print("Diagonal must be greater than width.")
                    continue

                length = math.sqrt(diagonal**2 - width**2)
                print("Missing length =", round(length, 4))

            elif choice == "6":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

diagonalofanirregularrectangle()