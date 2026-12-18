import random
import math

def automatedgeometryquestion():

    while True:
        print("\nAutomated Geometry Question Generator")
        print("1. Generate Triangle Questions")
        print("2. Generate Circle Questions")
        print("3. Generate Square Questions")
        print("4. Generate Rectangle Questions")
        print("5. Generate 3D Solid Questions")
        print("6. Generate Mixed Geometry Questions")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            base = random.randint(5, 20)
            height = random.randint(5, 15)
            print("\nQuestion: Find the area of a triangle.")
            print("Base:", base, "units")
            print("Height:", height, "units")
            print("Answer:", base * height / 2, "square units")

        elif choice == "2":
            radius = random.randint(2, 10)
            print("\nQuestion: Find the area and circumference of a circle.")
            print("Radius:", radius, "units")
            print("Area:", round(math.pi * radius ** 2, 2))
            print("Circumference:", round(2 * math.pi * radius, 2))

        elif choice == "3":
            side = random.randint(3, 15)
            print("\nQuestion: Find the area and perimeter of a square.")
            print("Side:", side, "units")
            print("Area:", side ** 2, "square units")
            print("Perimeter:", 4 * side, "units")

        elif choice == "4":
            length = random.randint(5, 20)
            breadth = random.randint(3, 12)
            print("\nQuestion: Find the area and perimeter of a rectangle.")
            print("Length:", length, "units")
            print("Breadth:", breadth, "units")
            print("Area:", length * breadth, "square units")
            print("Perimeter:", 2 * (length + breadth), "units")

        elif choice == "5":
            print("\nChoose a solid:")
            print("1. Cube")
            print("2. Cuboid")
            print("3. Cylinder")

            solid = input("Enter your choice: ")

            if solid == "1":
                side = random.randint(2, 10)
                print("Question: Find the volume of a cube.")
                print("Side:", side, "units")
                print("Answer:", side ** 3, "cubic units")

            elif solid == "2":
                length = random.randint(3, 10)
                breadth = random.randint(2, 8)
                height = random.randint(2, 8)
                print("Question: Find the volume of a cuboid.")
                print("Length:", length, "Breadth:", breadth, "Height:", height)
                print("Answer:", length * breadth * height, "cubic units")

            elif solid == "3":
                radius = random.randint(2, 8)
                height = random.randint(3, 12)
                volume = math.pi * radius ** 2 * height
                print("Question: Find the volume of a cylinder.")
                print("Radius:", radius, "Height:", height)
                print("Answer:", round(volume, 2), "cubic units")

            else:
                print("Invalid solid choice.")

        elif choice == "6":
            question_type = random.randint(1, 4)

            if question_type == 1:
                side = random.randint(3, 12)
                print("\nQuestion: Find the diagonal of a square with side", side)
                print("Answer:", round(side * math.sqrt(2), 2), "units")

            elif question_type == 2:
                radius = random.randint(2, 10)
                print("\nQuestion: Find the diameter of a circle with radius", radius)
                print("Answer:", 2 * radius, "units")

            elif question_type == 3:
                length = random.randint(5, 15)
                breadth = random.randint(3, 10)
                print("\nQuestion: Find the perimeter of a rectangle.")
                print("Length:", length, "Breadth:", breadth)
                print("Answer:", 2 * (length + breadth), "units")

            else:
                base = random.randint(5, 15)
                height = random.randint(4, 12)
                print("\nQuestion: Find the area of a triangle.")
                print("Base:", base, "Height:", height)
                print("Answer:", base * height / 2, "square units")

        elif choice == "7":
            print("Exiting Automated Geometry Question Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

automatedgeometryquestion()