import math

def similaritymeasurementerror():

    while True:
        print("\nSimilarity Measurement Error Detector")
        print("1. Check Side Measurement Error")
        print("2. Calculate Absolute Measurement Error")
        print("3. Calculate Percentage Error")
        print("4. Compare Two Scale Factors")
        print("5. Detect Proportional Side Errors")
        print("6. Calculate Corrected Side Measurement")
        print("7. Check Triangle Similarity with Tolerance")
        print("N. Exit")

        choice = input("Enter your choice: ").upper()

        if choice == "1":
            actual = float(input("Enter actual side length: "))
            measured = float(input("Enter measured side length: "))

            if actual > 0 and measured > 0:
                error = abs(actual - measured)
                print("Absolute Measurement Error:", error)

                if math.isclose(actual, measured, rel_tol=1e-9):
                    print("Measurement is accurate.")
                else:
                    print("Measurement contains an error.")
            else:
                print("Lengths must be positive.")

        elif choice == "2":
            actual = float(input("Enter actual measurement: "))
            measured = float(input("Enter measured measurement: "))

            if actual > 0 and measured > 0:
                error = abs(actual - measured)
                print("Absolute Error:", error)
            else:
                print("Measurements must be positive.")

        elif choice == "3":
            actual = float(input("Enter actual measurement: "))
            measured = float(input("Enter measured measurement: "))

            if actual > 0 and measured > 0:
                error = abs(actual - measured)
                percentage = (error / actual) * 100

                print("Absolute Error:", error)
                print("Percentage Error:", percentage, "%")
            else:
                print("Measurements must be positive.")

        elif choice == "4":
            scale1 = float(input("Enter first scale factor: "))
            scale2 = float(input("Enter second scale factor: "))

            if scale1 > 0 and scale2 > 0:
                difference = abs(scale1 - scale2)
                print("Scale Factor Difference:", difference)

                if math.isclose(scale1, scale2, rel_tol=1e-9):
                    print("Scale factors are equal.")
                else:
                    print("Scale factors are different.")
            else:
                print("Scale factors must be positive.")

        elif choice == "5":
            a1 = float(input("Enter first side of triangle 1: "))
            b1 = float(input("Enter corresponding first side of triangle 2: "))
            a2 = float(input("Enter second side of triangle 1: "))
            b2 = float(input("Enter corresponding second side of triangle 2: "))
            a3 = float(input("Enter third side of triangle 1: "))
            b3 = float(input("Enter corresponding third side of triangle 2: "))

            if min(a1, b1, a2, b2, a3, b3) > 0:
                ratios = [b1 / a1, b2 / a2, b3 / a3]

                average = sum(ratios) / 3
                errors = [abs(ratio - average) for ratio in ratios]

                print("First Scale Factor:", ratios[0])
                print("Second Scale Factor:", ratios[1])
                print("Third Scale Factor:", ratios[2])
                print("Average Scale Factor:", average)
                print("Maximum Ratio Deviation:", max(errors))

                if all(math.isclose(r, average, rel_tol=1e-6) for r in ratios):
                    print("Side measurements are proportional.")
                else:
                    print("Proportionality error detected.")
            else:
                print("All side lengths must be positive.")

        elif choice == "6":
            measured = float(input("Enter measured side length: "))
            error = float(input("Enter measurement correction (+/-): "))

            corrected = measured + error

            if measured > 0 and corrected > 0:
                print("Corrected Side Length:", corrected)
            else:
                print("Corrected length must be positive.")

        elif choice == "7":
            a1 = float(input("Enter first side of triangle 1: "))
            b1 = float(input("Enter corresponding first side of triangle 2: "))
            a2 = float(input("Enter second side of triangle 1: "))
            b2 = float(input("Enter corresponding second side of triangle 2: "))
            a3 = float(input("Enter third side of triangle 1: "))
            b3 = float(input("Enter corresponding third side of triangle 2: "))
            tolerance = float(input("Enter allowed percentage error: "))

            if min(a1, b1, a2, b2, a3, b3) > 0 and tolerance >= 0:
                valid1 = a1 + a2 > a3 and a1 + a3 > a2 and a2 + a3 > a1
                valid2 = b1 + b2 > b3 and b1 + b3 > b2 and b2 + b3 > b1

                if valid1 and valid2:
                    ratios = [b1 / a1, b2 / a2, b3 / a3]
                    average = sum(ratios) / 3

                    deviations = [
                        abs(ratio - average) / average * 100
                        for ratio in ratios
                    ]

                    print("Average Scale Factor:", average)
                    print("Maximum Percentage Deviation:", max(deviations), "%")

                    if max(deviations) <= tolerance:
                        print("Side ratios are within the allowed tolerance.")
                        print("Similarity is supported by SSS.")
                    else:
                        print("Measurement error exceeds the allowed tolerance.")
                        print("Similarity is not verified.")
                else:
                    print("One or both sets of measurements cannot form triangles.")
            else:
                print("Enter positive side lengths and non-negative tolerance.")

        elif choice == "N":
            print("Exiting Similarity Measurement Error Detector.")
            break

        else:
            print("Invalid choice. Please try again.")

similaritymeasurementerror()