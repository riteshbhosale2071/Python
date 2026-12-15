import math

def hemispherematerialcostestimator():

    while True:
        print("\nHemisphere Material Cost Estimator")
        print("1. Calculate Curved Surface Area")
        print("2. Calculate Total Surface Area")
        print("3. Calculate Volume")
        print("4. Calculate Material Cost from Curved Surface Area")
        print("5. Calculate Material Cost from Total Surface Area")
        print("6. Calculate Material Cost from Volume")
        print("7. Calculate Radius from Curved Surface Area")
        print("8. Calculate Radius from Volume")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            radius = float(input("Enter radius: "))
            if radius > 0:
                area = 2 * math.pi * radius ** 2
                print("Curved Surface Area =", area)
            else:
                print("Radius must be positive.")

        elif choice == "2":
            radius = float(input("Enter radius: "))
            if radius > 0:
                area = 3 * math.pi * radius ** 2
                print("Total Surface Area =", area)
            else:
                print("Radius must be positive.")

        elif choice == "3":
            radius = float(input("Enter radius: "))
            if radius > 0:
                volume = (2 / 3) * math.pi * radius ** 3
                print("Volume =", volume)
            else:
                print("Radius must be positive.")

        elif choice == "4":
            radius = float(input("Enter radius: "))
            rate = float(input("Enter material cost per square unit: "))
            if radius > 0 and rate > 0:
                area = 2 * math.pi * radius ** 2
                cost = area * rate
                print("Curved Surface Area =", area)
                print("Total Material Cost =", cost)
            else:
                print("Radius and rate must be positive.")

        elif choice == "5":
            radius = float(input("Enter radius: "))
            rate = float(input("Enter material cost per square unit: "))
            if radius > 0 and rate > 0:
                area = 3 * math.pi * radius ** 2
                cost = area * rate
                print("Total Surface Area =", area)
                print("Total Material Cost =", cost)
            else:
                print("Radius and rate must be positive.")

        elif choice == "6":
            radius = float(input("Enter radius: "))
            rate = float(input("Enter material cost per cubic unit: "))
            if radius > 0 and rate > 0:
                volume = (2 / 3) * math.pi * radius ** 3
                cost = volume * rate
                print("Volume =", volume)
                print("Total Material Cost =", cost)
            else:
                print("Radius and rate must be positive.")

        elif choice == "7":
            area = float(input("Enter curved surface area: "))
            if area > 0:
                radius = math.sqrt(area / (2 * math.pi))
                print("Radius =", radius)
            else:
                print("Area must be positive.")

        elif choice == "8":
            volume = float(input("Enter volume: "))
            if volume > 0:
                radius = ((3 * volume) / (2 * math.pi)) ** (1 / 3)
                print("Radius =", radius)
            else:
                print("Volume must be positive.")

        elif choice == "9":
            print("Exiting Hemisphere Material Cost Estimator.")
            break

        else:
            print("Invalid choice. Please try again.")

hemispherematerialcostestimator()