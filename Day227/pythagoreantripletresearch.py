import math

def pythagoreantripletresearch():
    print("Pythagorean Triplet Research Tool")
    print("1. Check Pythagorean Triplet")
    print("2. Generate Triplets up to a Limit")
    print("3. Generate Triplets for a Given Number")
    print("4. Find Primitive Triplets")
    print("5. Count Triplets up to a Limit")
    print("6. Find Triplets Containing a Specific Hypotenuse")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        a = int(input("Enter first positive integer: "))
        b = int(input("Enter second positive integer: "))
        c = int(input("Enter third positive integer: "))

        if min(a, b, c) <= 0:
            print("Numbers must be positive.")
            return

        sides = sorted([a, b, c])

        if sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2:
            print("Pythagorean Triplet:", tuple(sides))
        else:
            print("Not a Pythagorean Triplet.")

    elif choice in ("2", "4", "5"):
        limit = int(input("Enter maximum side length: "))

        if limit < 3:
            print("Limit must be at least 3.")
            return

        triplets = []

        for a in range(1, limit + 1):
            for b in range(a + 1, limit + 1):
                c_squared = a ** 2 + b ** 2
                c = math.isqrt(c_squared)

                if c <= limit and c > b and c * c == c_squared:
                    if choice != "4" or math.gcd(a, b) == 1:
                        triplets.append((a, b, c))

        if choice == "5":
            print("Total Pythagorean Triplets =", len(triplets))
        else:
            print("Pythagorean Triplets Found:")
            for triplet in triplets:
                print(triplet)
            print("Total =", len(triplets))

    elif choice == "3":
        number = int(input("Enter a positive integer: "))

        if number <= 0:
            print("Number must be positive.")
            return

        found = False

        for a in range(1, number):
            for b in range(a + 1, number):
                c = math.isqrt(a ** 2 + b ** 2)

                if c * c == a ** 2 + b ** 2 and number in (a, b, c):
                    print((a, b, c))
                    found = True

        if not found:
            print("No triplets found containing this number.")

    elif choice == "6":
        hypotenuse = int(input("Enter hypotenuse length: "))

        if hypotenuse <= 0:
            print("Hypotenuse must be positive.")
            return

        found = False

        for a in range(1, hypotenuse):
            b_squared = hypotenuse ** 2 - a ** 2
            b = math.isqrt(b_squared)

            if b > a and b * b == b_squared:
                print((a, b, hypotenuse))
                found = True

        if not found:
            print("No triplets found for this hypotenuse.")

    else:
        print("Invalid choice.")

pythagoreantripletresearch()