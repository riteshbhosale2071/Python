import math

def trianglemedianmeasurement():
    while True:
        print("Triangle Median Measurement Calculator :")
        print("1. Find median using three sides")
        print("2. Find median to side A")
        print("3. Find median to side B")
        print("4. Find median to side C")
        print("5. Verify median measurement")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and c + a > b:
                ma = 0.5 * math.sqrt(2*b**2 + 2*c**2 - a**2)
                mb = 0.5 * math.sqrt(2*a**2 + 2*c**2 - b**2)
                mc = 0.5 * math.sqrt(2*a**2 + 2*b**2 - c**2)

                print("Median to side A =", round(ma, 2))
                print("Median to side B =", round(mb, 2))
                print("Median to side C =", round(mc, 2))
            else:
                print("Invalid triangle sides.")

        elif choice == "2":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and c + a > b:
                median = 0.5 * math.sqrt(2*b**2 + 2*c**2 - a**2)
                print("Median to side A =", round(median, 2))
            else:
                print("Invalid triangle sides.")

        elif choice == "3":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and c + a > b:
                median = 0.5 * math.sqrt(2*a**2 + 2*c**2 - b**2)
                print("Median to side B =", round(median, 2))
            else:
                print("Invalid triangle sides.")

        elif choice == "4":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and c + a > b:
                median = 0.5 * math.sqrt(2*a**2 + 2*b**2 - c**2)
                print("Median to side C =", round(median, 2))
            else:
                print("Invalid triangle sides.")

        elif choice == "5":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))
            median = float(input("Enter median to side A: "))

            if a > 0 and b > 0 and c > 0 and median > 0 and a + b > c and b + c > a and c + a > b:
                expected = 0.5 * math.sqrt(2*b**2 + 2*c**2 - a**2)

                print("Calculated median =", round(expected, 2))

                if math.isclose(median, expected, rel_tol=1e-6):
                    print("Median relationship is verified.")
                else:
                    print("Median relationship is not satisfied.")
            else:
                print("Invalid measurements.")

        elif choice == "6":
            print("Exiting calculator.")
            break

        else:
            print("Invalid choice. Try again.")

trianglemedianmeasurement()