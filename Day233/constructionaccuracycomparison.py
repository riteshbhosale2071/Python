import math

def constructionaccuracycomparison():

    while True:
        print("\nConstruction Accuracy Comparison:")
        print("1. Compare Two Constructed Lengths")
        print("2. Compare Two Constructed Angles")
        print("3. Calculate Length Error")
        print("4. Calculate Angle Error")
        print("5. Calculate Percentage Error")
        print("6. Check Construction Accuracy")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            actual = float(input("Enter actual length: "))
            constructed = float(input("Enter constructed length: "))

            if actual <= 0 or constructed < 0:
                print("Enter valid positive lengths.")
            else:
                error = abs(actual - constructed)
                print("Length difference:", round(error, 4))

        elif choice == "2":
            actual = float(input("Enter actual angle in degrees: "))
            constructed = float(input("Enter constructed angle in degrees: "))

            if not 0 < actual <= 180 or not 0 < constructed <= 180:
                print("Enter valid angles between 0 and 180 degrees.")
            else:
                error = abs(actual - constructed)
                print("Angle difference:", round(error, 4), "degrees")

        elif choice == "3":
            actual = float(input("Enter actual length: "))
            constructed = float(input("Enter constructed length: "))

            if actual <= 0 or constructed < 0:
                print("Enter valid positive lengths.")
            else:
                error = abs(actual - constructed)
                print("Absolute Length Error:", round(error, 4))

        elif choice == "4":
            actual = float(input("Enter actual angle: "))
            constructed = float(input("Enter constructed angle: "))

            if not 0 <= actual <= 180 or not 0 <= constructed <= 180:
                print("Enter angles between 0 and 180 degrees.")
            else:
                error = abs(actual - constructed)
                print("Absolute Angle Error:", round(error, 4), "degrees")

        elif choice == "5":
            actual = float(input("Enter actual measurement: "))
            constructed = float(input("Enter constructed measurement: "))

            if actual <= 0 or constructed < 0:
                print("Enter valid measurements.")
            else:
                error = abs(actual - constructed)
                percentage = (error / actual) * 100
                print("Percentage Error:", round(percentage, 2), "%")

        elif choice == "6":
            actual = float(input("Enter actual measurement: "))
            constructed = float(input("Enter constructed measurement: "))
            tolerance = float(input("Enter allowed error tolerance: "))

            if actual <= 0 or constructed < 0 or tolerance < 0:
                print("Enter valid measurements and tolerance.")
            else:
                error = abs(actual - constructed)
                print("Measurement Error:", round(error, 4))

                if error <= tolerance:
                    print("Construction is accurate.")
                else:
                    print("Construction is not accurate.")

        elif choice == "7":
            print("Exiting Construction Accuracy Comparison.")
            break

        else:
            print("Invalid choice. Please try again.")

constructionaccuracycomparison()