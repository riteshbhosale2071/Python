def parallellineequation():
    while True:
        print("\nParallel Line Equation Generator:")
        print("1. Generate Parallel Line Using Slope and Point")
        print("2. Generate Parallel Line Using General Equation")
        print("3. Generate Parallel Line Using Two Points")
        print("4. Generate Multiple Parallel Lines")
        print("5. Check Whether Two Lines are Parallel")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            m = float(input("Enter slope: "))
            x1 = float(input("Enter point x coordinate: "))
            y1 = float(input("Enter point y coordinate: "))

            c = y1 - m * x1

            print("Parallel Line Equation:")
            print("y =", m, "x +", round(c, 4))

        elif choice == "2":
            a = float(input("Enter coefficient a: "))
            b = float(input("Enter coefficient b: "))
            c = float(input("Enter constant c: "))
            k = float(input("Enter new constant: "))

            if a == 0 and b == 0:
                print("Invalid line equation.")
            else:
                print("Original Line:", a, "x +", b, "y +", c, "= 0")
                print("Parallel Line:", a, "x +", b, "y +", k, "= 0")

        elif choice == "3":
            x1 = float(input("Enter first point x1: "))
            y1 = float(input("Enter first point y1: "))
            x2 = float(input("Enter second point x2: "))
            y2 = float(input("Enter second point y2: "))

            if x1 == x2 and y1 == y2:
                print("Two distinct points are required.")
            elif x1 == x2:
                k = float(input("Enter new x coordinate for parallel line: "))
                print("Parallel Line Equation: x =", k)
            else:
                m = (y2 - y1) / (x2 - x1)
                c = y1 - m * x1
                k = float(input("Enter new y-intercept: "))

                print("Original Line: y =", m, "x +", round(c, 4))
                print("Parallel Line: y =", m, "x +", k)

        elif choice == "4":
            m = float(input("Enter common slope: "))
            n = int(input("Enter number of parallel lines: "))

            if n <= 0:
                print("Enter a positive number of lines.")
            else:
                for i in range(n):
                    c = float(input("Enter y-intercept for line " + str(i + 1) + ": "))
                    print("Line", i + 1, ": y =", m, "x +", c)

        elif choice == "5":
            a1 = float(input("Enter first line coefficient a1: "))
            b1 = float(input("Enter first line coefficient b1: "))
            c1 = float(input("Enter first line constant c1: "))

            a2 = float(input("Enter second line coefficient a2: "))
            b2 = float(input("Enter second line coefficient b2: "))
            c2 = float(input("Enter second line constant c2: "))

            if (a1 == 0 and b1 == 0) or (a2 == 0 and b2 == 0):
                print("Invalid line equation.")
            elif abs(a1 * b2 - a2 * b1) < 1e-10:
                if abs(a1 * c2 - a2 * c1) < 1e-10 and abs(b1 * c2 - b2 * c1) < 1e-10:
                    print("The lines are coincident.")
                else:
                    print("The lines are parallel.")
            else:
                print("The lines are not parallel.")

        elif choice == "6":
            print("Exiting Parallel Line Equation Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

parallellineequation()