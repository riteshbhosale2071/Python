def pythagoreantripletfrequency():
    print("Pythagorean Triplet Frequency Counter :")

    while True:
        print("\n1. Count triplets in a list")
        print("2. Count triplets within a range")
        print("3. Find frequency of a specific triplet")
        print("4. Count unique Pythagorean triplets")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            numbers = list(map(int, input(
                "Enter numbers separated by spaces: ").split()))

            frequency = 0
            triplets = []

            for i in range(len(numbers)):
                for j in range(i + 1, len(numbers)):
                    for k in range(j + 1, len(numbers)):
                        a, b, c = sorted(
                            [numbers[i], numbers[j], numbers[k]])

                        if a > 0 and a**2 + b**2 == c**2:
                            frequency += 1
                            triplets.append((a, b, c))

            print("Total Pythagorean triplets:", frequency)
            print("Triplets found:", triplets)

        elif choice == "2":
            limit = int(input("Enter upper limit: "))

            if limit < 1:
                print("Enter a positive upper limit.")
            else:
                frequency = 0
                triplets = []

                for a in range(1, limit + 1):
                    for b in range(a, limit + 1):
                        c_squared = a**2 + b**2
                        c = int(c_squared**0.5)

                        if c <= limit and c*c == c_squared:
                            frequency += 1
                            triplets.append((a, b, c))

                print("Total triplets:", frequency)
                print("Triplets:", triplets)

        elif choice == "3":
            a = int(input("Enter first side: "))
            b = int(input("Enter second side: "))
            c = int(input("Enter third side: "))

            if min(a, b, c) <= 0:
                print("All sides must be positive integers.")
            else:
                x, y, z = sorted([a, b, c])

                if x**2 + y**2 == z**2:
                    numbers = list(map(int, input(
                        "Enter dataset separated by spaces: ").split()))

                    frequency = 0

                    for i in range(len(numbers)):
                        for j in range(i + 1, len(numbers)):
                            for k in range(j + 1, len(numbers)):
                                triplet = sorted(
                                    [numbers[i], numbers[j], numbers[k]])

                                if triplet == [x, y, z]:
                                    frequency += 1

                    print("Frequency of triplet:", frequency)
                else:
                    print("The entered sides are not a Pythagorean triplet.")

        elif choice == "4":
            limit = int(input("Enter upper limit: "))

            if limit < 1:
                print("Enter a positive upper limit.")
            else:
                unique_triplets = set()

                for a in range(1, limit + 1):
                    for b in range(a + 1, limit + 1):
                        c_squared = a**2 + b**2
                        c = int(c_squared**0.5)

                        if c <= limit and c*c == c_squared:
                            unique_triplets.add((a, b, c))

                print("Number of unique triplets:", len(unique_triplets))
                print("Unique triplets:", sorted(unique_triplets))

        elif choice == "5":
            print("Exiting Pythagorean Triplet Frequency Counter.")
            break

        else:
            print("Invalid choice. Please try again.")

pythagoreantripletfrequency()