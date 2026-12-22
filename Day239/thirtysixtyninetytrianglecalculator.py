import math

def thirtysixtyninetytrianglecalculator():

    while True:
        print("\nThirty-Sixty-Ninety Triangle Calculator")
        print("1. Calculate Sides from Shortest Side")
        print("2. Calculate Sides from Longer Side")
        print("3. Calculate Sides from Hypotenuse")
        print("4. Calculate Triangle Area")
        print("5. Calculate Triangle Perimeter")
        print("6. Verify Thirty-Sixty-Ninety Side Ratio")
        print("7. Calculate Missing Side")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            short = float(input("Enter shortest side: "))

            if short > 0:
                long = short * math.sqrt(3)
                hypotenuse = 2 * short

                print("Shortest Side:", short)
                print("Longer Side:", long)
                print("Hypotenuse:", hypotenuse)
            else:
                print("Side length must be positive.")

        elif choice == "2":
            long = float(input("Enter longer side: "))

            if long > 0:
                short = long / math.sqrt(3)
                hypotenuse = 2 * short

                print("Shortest Side:", short)
                print("Longer Side:", long)
                print("Hypotenuse:", hypotenuse)
            else:
                print("Side length must be positive.")

        elif choice == "3":
            hypotenuse = float(input("Enter hypotenuse: "))

            if hypotenuse > 0:
                short = hypotenuse / 2
                long = short * math.sqrt(3)

                print("Shortest Side:", short)
                print("Longer Side:", long)
                print("Hypotenuse:", hypotenuse)
            else:
                print("Hypotenuse must be positive.")

        elif choice == "4":
            short = float(input("Enter shortest side: "))

            if short > 0:
                area = (math.sqrt(3) / 2) * short ** 2
                print("Triangle Area:", area)
            else:
                print("Side length must be positive.")

        elif choice == "5":
            short = float(input("Enter shortest side: "))

            if short > 0:
                perimeter = short * (3 + math.sqrt(3))
                print("Triangle Perimeter:", perimeter)
            else:
                print("Side length must be positive.")

        elif choice == "6":
            short = float(input("Enter shortest side: "))
            long = float(input("Enter longer side: "))
            hypotenuse = float(input("Enter hypotenuse: "))

            if min(short, long, hypotenuse) > 0:
                expected_long = short * math.sqrt(3)
                expected_hypotenuse = 2 * short

                if (math.isclose(long, expected_long, rel_tol=1e-6)
                        and math.isclose(hypotenuse, expected_hypotenuse, rel_tol=1e-6)):
                    print("Side ratio is correct.")
                    print("Triangle follows the 1 : √3 : 2 ratio.")
                else:
                    print("Side ratio is incorrect.")
            else:
                print("All side lengths must be positive.")

        elif choice == "7":
            print("1. Find Shortest Side")
            print("2. Find Longer Side")
            print("3. Find Hypotenuse")

            option = input("Enter your choice: ")

            if option == "1":
                long = float(input("Enter longer side: "))
                hypotenuse = float(input("Enter hypotenuse: "))

                if long > 0 and hypotenuse > 0:
                    short1 = long / math.sqrt(3)
                    short2 = hypotenuse / 2

                    if math.isclose(short1, short2, rel_tol=1e-6):
                        print("Shortest Side:", short1)
                    else:
                        print("Given sides do not match the required ratio.")
                else:
                    print("Side lengths must be positive.")

            elif option == "2":
                short = float(input("Enter shortest side: "))

                if short > 0:
                    print("Longer Side:", short * math.sqrt(3))
                else:
                    print("Side length must be positive.")

            elif option == "3":
                short = float(input("Enter shortest side: "))

                if short > 0:
                    print("Hypotenuse:", 2 * short)
                else:
                    print("Side length must be positive.")

            else:
                print("Invalid choice.")

        elif choice == "N":
            print("Exiting Thirty-Sixty-Ninety Triangle Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

thirtysixtyninetytrianglecalculator()