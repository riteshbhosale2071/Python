import math

def chorddistanceranking():

    while True:
        print("\nChord Distance Ranking ")
        print("1. Rank chords by distance from center")
        print("2. Rank chords using their lengths")
        print("3. Compare two chord distances")
        print("4. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1" or choice == "2":
                radius = float(input("Enter circle radius: "))
                n = int(input("Enter number of chords: "))

                if radius <= 0 or n <= 0:
                    print("Radius and number of chords must be positive.")
                    continue

                chords = []

                for i in range(n):
                    if choice == "1":
                        distance = float(input(f"Enter distance of chord {i + 1}: "))

                        if not 0 <= distance < radius:
                            print("Invalid distance.")
                            break

                        length = 2 * math.sqrt(radius**2 - distance**2)

                    else:
                        length = float(input(f"Enter length of chord {i + 1}: "))

                        if not 0 < length <= 2 * radius:
                            print("Invalid chord length.")
                            break

                        distance = math.sqrt(radius**2 - (length / 2)**2)

                    chords.append((i + 1, distance, length))

                else:
                    chords.sort(key=lambda chord: chord[1])

                    print("\n--- Ranking from Nearest to Farthest ---")
                    for number, distance, length in chords:
                        print(f"Chord {number}: Distance = {distance:.4f}, "
                              f"Length = {length:.4f}")

            elif choice == "3":
                d1 = float(input("Enter first chord distance: "))
                d2 = float(input("Enter second chord distance: "))

                if min(d1, d2) < 0:
                    print("Distances cannot be negative.")
                    continue

                if math.isclose(d1, d2):
                    print("Both chords are equally distant from the center.")
                elif d1 < d2:
                    print("First chord is closer to the center.")
                else:
                    print("Second chord is closer to the center.")

                print("Distance difference =", round(abs(d1 - d2), 4))

            elif choice == "4":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

chorddistanceranking()