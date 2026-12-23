import math

def geometricmeantriple():

    while True:
        print("\nGeometric Mean Triple Generator")
        print("1. Generate Triple Using Two Numbers")
        print("2. Generate Triple Using First and Middle Numbers")
        print("3. Generate Triple Using Middle and Last Numbers")
        print("4. Generate Triple Using Middle Number")
        print("5. Verify Geometric Mean Triple")
        print("6. Generate Multiple Integer Triples")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            a = float(input("Enter first number: "))
            c = float(input("Enter last number: "))

            if a > 0 and c > 0:
                b = math.sqrt(a * c)
                print("Geometric Mean:", round(b, 2))
                print("Geometric Mean Triple:", a, round(b, 2), c)
            else:
                print("Numbers must be positive.")

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter middle number: "))

            if a > 0 and b > 0:
                c = b ** 2 / a
                print("Last Number:", round(c, 2))
                print("Geometric Mean Triple:", a, b, round(c, 2))
            else:
                print("Numbers must be positive.")

        elif choice == "3":
            b = float(input("Enter middle number: "))
            c = float(input("Enter last number: "))

            if b > 0 and c > 0:
                a = b ** 2 / c
                print("First Number:", round(a, 2))
                print("Geometric Mean Triple:", round(a, 2), b, c)
            else:
                print("Numbers must be positive.")

        elif choice == "4":
            b = float(input("Enter middle number: "))
            ratio = float(input("Enter common ratio: "))

            if b > 0 and ratio > 0:
                a = b / ratio
                c = b * ratio
                print("Geometric Mean Triple:",
                      round(a, 2), b, round(c, 2))
            else:
                print("Middle number and ratio must be positive.")

        elif choice == "5":
            a = float(input("Enter first number: "))
            b = float(input("Enter middle number: "))
            c = float(input("Enter last number: "))

            if a > 0 and b > 0 and c > 0:
                if math.isclose(b ** 2, a * c, rel_tol=1e-6):
                    print("Valid Geometric Mean Triple.")
                else:
                    print("Not a Geometric Mean Triple.")
            else:
                print("Numbers must be positive.")

        elif choice == "6":
            limit = int(input("Enter maximum value of m: "))

            if limit >= 2:
                print("\nInteger Geometric Mean Triples:")

                for m in range(2, limit + 1):
                    for n in range(1, m):
                        a = n ** 2
                        b = n * m
                        c = m ** 2
                        print(a, b, c)
            else:
                print("Enter an integer greater than or equal to 2.")

        elif choice == "7":
            print("Exiting Geometric Mean Triple Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

geometricmeantriple()