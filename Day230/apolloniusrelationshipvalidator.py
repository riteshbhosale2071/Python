import math

def apolloniusrelationshipvalidator():
    while True:
        print("Apollonius Relationship Validator :")
        print("1. Find median using three sides")
        print("2. Verify Apollonius theorem")
        print("3. Find unknown side using median")
        print("4. Find median using two sides and median")
        print("5. Find squared side relationship")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))

            if a > 0 and b > 0 and c > 0 and a + b > c and b + c > a and c + a > b:
                median = 0.5 * math.sqrt(2*b**2 + 2*c**2 - a**2)
                print("Median to side A =", round(median, 2))
            else:
                print("Invalid triangle sides.")

        elif choice == "2":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))
            median = float(input("Enter median to side A: "))

            if a > 0 and b > 0 and c > 0 and median > 0:
                if a + b > c and b + c > a and c + a > b:
                    left = b**2 + c**2
                    right = 2 * (median**2 + (a/2)**2)

                    print("Left side =", round(left, 2))
                    print("Right side =", round(right, 2))

                    if math.isclose(left, right, rel_tol=1e-6):
                        print("Apollonius theorem is verified.")
                    else:
                        print("Apollonius theorem is not satisfied.")
                else:
                    print("Invalid triangle sides.")
            else:
                print("Values must be positive.")

        elif choice == "3":
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))
            median = float(input("Enter median to unknown side A: "))

            if b > 0 and c > 0 and median > 0:
                a_squared = 2*b**2 + 2*c**2 - 4*median**2

                if a_squared > 0:
                    a = math.sqrt(a_squared)
                    print("Unknown side A =", round(a, 2))
                else:
                    print("No valid positive side exists.")
            else:
                print("Values must be positive.")

        elif choice == "4":
            a = float(input("Enter side A: "))
            b = float(input("Enter side B: "))
            median = float(input("Enter median to side A: "))

            if a > 0 and b > 0 and median > 0:
                c_squared = 2*median**2 + (a**2)/2 - b**2

                if c_squared > 0:
                    c = math.sqrt(c_squared)
                    print("Third side C =", round(c, 2))
                else:
                    print("No valid positive third side exists.")
            else:
                print("Values must be positive.")

        elif choice == "5":
            b = float(input("Enter side B: "))
            c = float(input("Enter side C: "))
            median = float(input("Enter median to side A: "))
            a = float(input("Enter side A: "))

            if a > 0 and b > 0 and c > 0 and median > 0:
                left = b**2 + c**2
                right = 2*median**2 + (a**2)/2

                print("Sum of squared sides =", round(left, 2))
                print("Apollonius expression =", round(right, 2))

                if math.isclose(left, right, rel_tol=1e-6):
                    print("Relationship is verified.")
                else:
                    print("Relationship is not satisfied.")
            else:
                print("Values must be positive.")

        elif choice == "6":
            print("Exiting validator.")
            break

        else:
            print("Invalid choice. Try again.")

apolloniusrelationshipvalidator()