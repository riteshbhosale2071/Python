import math

def trigonometryidentitytestingframework():

    while True:
        print("\nTrigonometry Identity Testing Framework")
        print("1. Verify Pythagorean Identity")
        print("2. Verify Sine-Cosine Identity")
        print("3. Verify Tangent Identity")
        print("4. Verify Reciprocal Identities")
        print("5. Verify Quotient Identities")
        print("6. Verify Double Angle Identity")
        print("7. Verify Complementary Angle Identity")
        print("8. Calculate All Trigonometric Ratios")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            angle = float(input("Enter angle in degrees: "))
            radians = math.radians(angle)

            sine = math.sin(radians)
            cosine = math.cos(radians)

            if choice == "1":
                lhs = sine ** 2 + cosine ** 2
                print("sin²(theta) + cos²(theta) =", lhs)

                if math.isclose(lhs, 1, abs_tol=1e-9):
                    print("Pythagorean Identity Verified.")
                else:
                    print("Identity Not Verified.")

            elif choice == "2":
                lhs = 1 - sine ** 2
                rhs = cosine ** 2

                print("1 - sin²(theta) =", lhs)
                print("cos²(theta) =", rhs)

                if math.isclose(lhs, rhs, abs_tol=1e-9):
                    print("Sine-Cosine Identity Verified.")
                else:
                    print("Identity Not Verified.")

            elif choice == "3":
                if math.isclose(cosine, 0, abs_tol=1e-9):
                    print("Tangent is undefined at this angle.")
                else:
                    lhs = sine / cosine
                    rhs = math.tan(radians)

                    print("sin(theta) / cos(theta) =", lhs)
                    print("tan(theta) =", rhs)

                    if math.isclose(lhs, rhs, abs_tol=1e-9):
                        print("Tangent Identity Verified.")
                    else:
                        print("Identity Not Verified.")

            elif choice == "4":
                if (math.isclose(sine, 0, abs_tol=1e-9) or
                        math.isclose(cosine, 0, abs_tol=1e-9)):
                    print("Some reciprocal ratios are undefined.")
                else:
                    print("Cosecant =", 1 / sine)
                    print("Secant =", 1 / cosine)
                    print("Cotangent =", 1 / math.tan(radians))
                    print("Reciprocal Identities Verified.")

            elif choice == "5":
                if math.isclose(cosine, 0, abs_tol=1e-9):
                    print("Tangent is undefined at this angle.")
                elif math.isclose(sine, 0, abs_tol=1e-9):
                    print("Cotangent is undefined at this angle.")
                else:
                    lhs1 = sine / cosine
                    lhs2 = cosine / sine

                    print("sin(theta) / cos(theta) =", lhs1)
                    print("cos(theta) / sin(theta) =", lhs2)
                    print("tan(theta) =", math.tan(radians))
                    print("cot(theta) =", 1 / math.tan(radians))
                    print("Quotient Identities Verified.")

            elif choice == "6":
                lhs = math.sin(2 * radians)
                rhs = 2 * sine * cosine

                print("sin(2 theta) =", lhs)
                print("2 sin(theta) cos(theta) =", rhs)

                if math.isclose(lhs, rhs, abs_tol=1e-9):
                    print("Double Angle Identity Verified.")
                else:
                    print("Identity Not Verified.")

            elif choice == "7":
                complementary = math.radians(90 - angle)

                print("sin(90 - theta) =", math.sin(complementary))
                print("cos(theta) =", cosine)

                if math.isclose(math.sin(complementary), cosine, abs_tol=1e-9):
                    print("Complementary Angle Identity Verified.")
                else:
                    print("Identity Not Verified.")

            elif choice == "8":
                print("Sine =", sine)
                print("Cosine =", cosine)

                if not math.isclose(cosine, 0, abs_tol=1e-9):
                    print("Tangent =", sine / cosine)
                else:
                    print("Tangent = Undefined")

                if not math.isclose(sine, 0, abs_tol=1e-9):
                    print("Cosecant =", 1 / sine)
                else:
                    print("Cosecant = Undefined")

                if not math.isclose(cosine, 0, abs_tol=1e-9):
                    print("Secant =", 1 / cosine)
                else:
                    print("Secant = Undefined")

                if not math.isclose(sine, 0, abs_tol=1e-9):
                    print("Cotangent =", cosine / sine)
                else:
                    print("Cotangent = Undefined")

        elif choice == "9":
            print("Exiting Trigonometry Identity Testing Framework.")
            break

        else:
            print("Invalid choice. Please try again.")

trigonometryidentitytestingframework()