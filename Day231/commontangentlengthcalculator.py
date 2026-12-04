import math

def commontangentlengthcalculator():

    while True:
        print("Common Tangent Length Calculator :")
        print("1. Direct Common Tangent Length")
        print("2. Transverse Common Tangent Length")
        print("3. Find Center Distance")
        print("4. Find Radius of First Circle")
        print("5. Find Radius of Second Circle")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d <= 0:
                print("Values must be positive.")
            elif d < abs(r1 - r2):
                print("Direct common tangent does not exist.")
            else:
                length = math.sqrt(d**2 - (r1 - r2)**2)
                print("Direct common tangent length:", round(length, 2))

        elif choice == "2":
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))
            d = float(input("Enter distance between centers: "))

            if r1 <= 0 or r2 <= 0 or d <= 0:
                print("Values must be positive.")
            elif d < r1 + r2:
                print("Transverse common tangent does not exist.")
            else:
                length = math.sqrt(d**2 - (r1 + r2)**2)
                print("Transverse common tangent length:", round(length, 2))

        elif choice == "3":
            length = float(input("Enter tangent length: "))
            r1 = float(input("Enter radius of first circle: "))
            r2 = float(input("Enter radius of second circle: "))

            if length < 0 or r1 <= 0 or r2 <= 0:
                print("Enter valid values.")
            else:
                d = math.sqrt(length**2 + (r1 - r2)**2)
                print("Center distance for direct tangent:", round(d, 2))

        elif choice == "4":
            d = float(input("Enter distance between centers: "))
            r2 = float(input("Enter radius of second circle: "))
            length = float(input("Enter direct common tangent length: "))

            if d <= 0 or r2 <= 0 or length < 0:
                print("Enter valid values.")
            elif length > d:
                print("Invalid tangent length.")
            else:
                difference = math.sqrt(d**2 - length**2)
                print("Possible radius of first circle:", round(r2 + difference, 2),
                      "or", round(r2 - difference, 2))

        elif choice == "5":
            d = float(input("Enter distance between centers: "))
            r1 = float(input("Enter radius of first circle: "))
            length = float(input("Enter direct common tangent length: "))

            if d <= 0 or r1 <= 0 or length < 0:
                print("Enter valid values.")
            elif length > d:
                print("Invalid tangent length.")
            else:
                difference = math.sqrt(d**2 - length**2)
                print("Possible radius of second circle:", round(r1 + difference, 2),
                      "or", round(r1 - difference, 2))

        elif choice == "6":
            print("Exiting Common Tangent Length Calculator.")
            break

        else:
            print("Invalid choice. Please try again.")

commontangentlengthcalculator()