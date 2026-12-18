import math

def geometryanswerevaluation():

    while True:
        print("\nGeometry Answer Evaluation System")
        print("1. Evaluate Triangle Area")
        print("2. Evaluate Circle Area")
        print("3. Evaluate Rectangle Area")
        print("4. Evaluate Square Perimeter")
        print("5. Evaluate Cube Volume")
        print("6. Evaluate Cylinder Volume")
        print("7. Evaluate Pythagorean Theorem")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            base = float(input("Enter triangle base: "))
            height = float(input("Enter triangle height: "))
            answer = float(input("Enter your answer: "))

            if base > 0 and height > 0:
                correct = (base * height) / 2
                print("Correct Answer:", round(correct, 2))

                if math.isclose(answer, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Correct Answer!")
                else:
                    print("Result: Incorrect Answer.")

            else:
                print("Base and height must be positive.")

        elif choice == "2":
            radius = float(input("Enter circle radius: "))
            answer = float(input("Enter your answer: "))

            if radius > 0:
                correct = math.pi * radius ** 2
                print("Correct Answer:", round(correct, 2))

                if math.isclose(answer, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Correct Answer!")
                else:
                    print("Result: Incorrect Answer.")

            else:
                print("Radius must be positive.")

        elif choice == "3":
            length = float(input("Enter rectangle length: "))
            breadth = float(input("Enter rectangle breadth: "))
            answer = float(input("Enter your answer: "))

            if length > 0 and breadth > 0:
                correct = length * breadth
                print("Correct Answer:", round(correct, 2))

                if math.isclose(answer, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Correct Answer!")
                else:
                    print("Result: Incorrect Answer.")

            else:
                print("Dimensions must be positive.")

        elif choice == "4":
            side = float(input("Enter square side: "))
            answer = float(input("Enter your answer: "))

            if side > 0:
                correct = 4 * side
                print("Correct Answer:", round(correct, 2))

                if math.isclose(answer, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Correct Answer!")
                else:
                    print("Result: Incorrect Answer.")

            else:
                print("Side must be positive.")

        elif choice == "5":
            side = float(input("Enter cube side: "))
            answer = float(input("Enter your answer: "))

            if side > 0:
                correct = side ** 3
                print("Correct Answer:", round(correct, 2))

                if math.isclose(answer, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Correct Answer!")
                else:
                    print("Result: Incorrect Answer.")

            else:
                print("Side must be positive.")

        elif choice == "6":
            radius = float(input("Enter cylinder radius: "))
            height = float(input("Enter cylinder height: "))
            answer = float(input("Enter your answer: "))

            if radius > 0 and height > 0:
                correct = math.pi * radius ** 2 * height
                print("Correct Answer:", round(correct, 2))

                if math.isclose(answer, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Correct Answer!")
                else:
                    print("Result: Incorrect Answer.")

            else:
                print("Dimensions must be positive.")

        elif choice == "7":
            a = float(input("Enter first side: "))
            b = float(input("Enter second side: "))
            c = float(input("Enter hypotenuse: "))

            if a > 0 and b > 0 and c > 0:
                correct = math.sqrt(a ** 2 + b ** 2)
                print("Calculated Hypotenuse:", round(correct, 2))

                if math.isclose(c, correct, rel_tol=1e-5, abs_tol=0.01):
                    print("Result: Pythagorean Theorem Verified!")
                else:
                    print("Result: Pythagorean Theorem Not Verified.")

            else:
                print("All sides must be positive.")

        elif choice == "8":
            print("Exiting Geometry Answer Evaluation System.")
            break

        else:
            print("Invalid choice. Please try again.")

geometryanswerevaluation()