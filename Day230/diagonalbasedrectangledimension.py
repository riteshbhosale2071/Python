import math

def diagonalbasedrectangledimension():
    while True:
        print("Diagonal-Based Rectangle Dimension Finder :")
        print("1. Find diagonal using length and width")
        print("2. Find width using diagonal and length")
        print("3. Find length using diagonal and width")
        print("4. Find dimensions using diagonal and aspect ratio")
        print("5. Find area using diagonal and one side")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            length = float(input("Enter rectangle length: "))
            width = float(input("Enter rectangle width: "))

            if length > 0 and width > 0:
                diagonal = math.sqrt(length**2 + width**2)
                print("Diagonal =", round(diagonal, 2))
            else:
                print("Dimensions must be positive.")

        elif choice == "2":
            diagonal = float(input("Enter diagonal: "))
            length = float(input("Enter length: "))

            if diagonal > length > 0:
                width = math.sqrt(diagonal**2 - length**2)
                print("Width =", round(width, 2))
            else:
                print("Invalid measurements.")

        elif choice == "3":
            diagonal = float(input("Enter diagonal: "))
            width = float(input("Enter width: "))

            if diagonal > width > 0:
                length = math.sqrt(diagonal**2 - width**2)
                print("Length =", round(length, 2))
            else:
                print("Invalid measurements.")

        elif choice == "4":
            diagonal = float(input("Enter diagonal: "))
            ratio = float(input("Enter length-to-width ratio: "))

            if diagonal > 0 and ratio > 0:
                width = diagonal / math.sqrt(ratio**2 + 1)
                length = ratio * width

                print("Length =", round(length, 2))
                print("Width =", round(width, 2))
            else:
                print("Values must be positive.")

        elif choice == "5":
            diagonal = float(input("Enter diagonal: "))
            side = float(input("Enter one side: "))

            if diagonal > side > 0:
                other_side = math.sqrt(diagonal**2 - side**2)
                area = side * other_side

                print("Other side =", round(other_side, 2))
                print("Rectangle area =", round(area, 2))
            else:
                print("Invalid measurements.")

        elif choice == "6":
            print("Exiting finder.")
            break

        else:
            print("Invalid choice. Try again.")

diagonalbasedrectangledimension()