def trigonometricexpressionsimplifier():
    import math

    while True:
        print("\nTrigonometric Expression Simplifier:")
        print("1. Simplify sin²θ + cos²θ")
        print("2. Simplify 1 + tan²θ")
        print("3. Simplify 1 + cot²θ")
        print("4. Simplify sinθ / cosθ")
        print("5. Simplify cosθ / sinθ")
        print("6. Simplify sec²θ - tan²θ")
        print("7. Simplify csc²θ - cot²θ")
        print("8. Calculate Trigonometric Expression")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("sin²θ + cos²θ = 1")

        elif choice == "2":
            print("1 + tan²θ = sec²θ")

        elif choice == "3":
            print("1 + cot²θ = csc²θ")

        elif choice == "4":
            print("sinθ / cosθ = tanθ")

        elif choice == "5":
            print("cosθ / sinθ = cotθ")

        elif choice == "6":
            print("sec²θ - tan²θ = 1")

        elif choice == "7":
            print("csc²θ - cot²θ = 1")

        elif choice == "8":
            angle = float(input("Enter angle in degrees: "))

            radians = math.radians(angle)

            print("\nSelect Expression:")
            print("1. sinθ + cosθ")
            print("2. sinθ * cosθ")
            print("3. tanθ + cotθ")
            print("4. secθ + cscθ")
            print("5. sin²θ + cos²θ")

            option = input("Enter expression choice: ")

            sine = math.sin(radians)
            cosine = math.cos(radians)

            if option == "1":
                result = sine + cosine
                print("Result:", round(result, 4))

            elif option == "2":
                result = sine * cosine
                print("Result:", round(result, 4))

            elif option == "3":
                if abs(sine) < 1e-10 or abs(cosine) < 1e-10:
                    print("Expression is undefined for this angle.")
                else:
                    result = cosine / sine + sine / cosine
                    print("Result:", round(result, 4))

            elif option == "4":
                if abs(sine) < 1e-10 or abs(cosine) < 1e-10:
                    print("Expression is undefined for this angle.")
                else:
                    result = 1 / cosine + 1 / sine
                    print("Result:", round(result, 4))

            elif option == "5":
                result = sine ** 2 + cosine ** 2
                print("Result:", round(result, 4))

            else:
                print("Invalid expression choice.")

        elif choice == "9":
            print("Exiting Trigonometric Expression Simplifier.")
            break

        else:
            print("Invalid choice. Please try again.")

trigonometricexpressionsimplifier()