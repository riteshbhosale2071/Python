import math

def frustumdimensionrecovery():

    while True:
        print("\nFrustum Dimension Recovery")
        print("1. Calculate Volume")
        print("2. Calculate Curved Surface Area")
        print("3. Calculate Total Surface Area")
        print("4. Calculate Slant Height")
        print("5. Calculate Height from Slant Height")
        print("6. Calculate Top Radius from Volume")
        print("7. Calculate Bottom Radius from Volume")
        print("8. Calculate Volume from Given Dimensions")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            R = float(input("Enter bottom radius: "))
            r = float(input("Enter top radius: "))
            h = float(input("Enter height: "))

            if R > 0 and r > 0 and h > 0 and R >= r:
                volume = (math.pi * h / 3) * (R ** 2 + r ** 2 + R * r)
                print("Volume =", volume)
            else:
                print("Enter valid positive dimensions with bottom radius >= top radius.")

        elif choice == "2":
            R = float(input("Enter bottom radius: "))
            r = float(input("Enter top radius: "))
            l = float(input("Enter slant height: "))

            if R > 0 and r > 0 and l > 0 and R >= r:
                area = math.pi * (R + r) * l
                print("Curved Surface Area =", area)
            else:
                print("Enter valid positive dimensions.")

        elif choice == "3":
            R = float(input("Enter bottom radius: "))
            r = float(input("Enter top radius: "))
            l = float(input("Enter slant height: "))

            if R > 0 and r > 0 and l > 0 and R >= r:
                curved_area = math.pi * (R + r) * l
                total_area = curved_area + math.pi * (R ** 2 + r ** 2)
                print("Total Surface Area =", total_area)
            else:
                print("Enter valid positive dimensions.")

        elif choice == "4":
            R = float(input("Enter bottom radius: "))
            r = float(input("Enter top radius: "))
            h = float(input("Enter height: "))

            if R > 0 and r > 0 and h > 0 and R >= r:
                slant = math.sqrt(h ** 2 + (R - r) ** 2)
                print("Slant Height =", slant)
            else:
                print("Enter valid positive dimensions.")

        elif choice == "5":
            R = float(input("Enter bottom radius: "))
            r = float(input("Enter top radius: "))
            l = float(input("Enter slant height: "))

            if R > 0 and r > 0 and l > 0 and R >= r:
                if l >= R - r:
                    height = math.sqrt(l ** 2 - (R - r) ** 2)
                    print("Height =", height)
                else:
                    print("Slant height is too small.")
            else:
                print("Enter valid positive dimensions.")

        elif choice == "6":
            volume = float(input("Enter volume: "))
            R = float(input("Enter bottom radius: "))
            h = float(input("Enter height: "))

            if volume > 0 and R > 0 and h > 0:
                value = (3 * volume / (math.pi * h)) - R ** 2
                discriminant = 4 * R ** 2 + 4 * value

                if value >= 0 and discriminant >= 0:
                    r = (-R + math.sqrt(discriminant)) / 2
                    if r > 0 and r <= R:
                        print("Top Radius =", r)
                    else:
                        print("No valid top radius found.")
                else:
                    print("No real top radius exists.")
            else:
                print("Enter valid positive values.")

        elif choice == "7":
            volume = float(input("Enter volume: "))
            r = float(input("Enter top radius: "))
            h = float(input("Enter height: "))

            if volume > 0 and r > 0 and h > 0:
                value = (3 * volume / (math.pi * h)) - r ** 2
                discriminant = 4 * r ** 2 + 4 * value

                if value >= 0 and discriminant >= 0:
                    R = (-r + math.sqrt(discriminant)) / 2
                    if R >= r:
                        print("Bottom Radius =", R)
                    else:
                        print("No valid bottom radius found.")
                else:
                    print("No real bottom radius exists.")
            else:
                print("Enter valid positive values.")

        elif choice == "8":
            R = float(input("Enter bottom radius: "))
            r = float(input("Enter top radius: "))
            h = float(input("Enter height: "))

            if R > 0 and r > 0 and h > 0 and R >= r:
                volume = (math.pi * h / 3) * (R ** 2 + r ** 2 + R * r)
                slant = math.sqrt(h ** 2 + (R - r) ** 2)
                curved_area = math.pi * (R + r) * slant
                total_area = curved_area + math.pi * (R ** 2 + r ** 2)

                print("Volume =", volume)
                print("Slant Height =", slant)
                print("Curved Surface Area =", curved_area)
                print("Total Surface Area =", total_area)
            else:
                print("Enter valid positive dimensions.")

        elif choice == "9":
            print("Exiting Frustum Dimension Recovery.")
            break

        else:
            print("Invalid choice. Please try again.")

frustumdimensionrecovery()