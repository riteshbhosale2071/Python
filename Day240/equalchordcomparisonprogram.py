import math

def equalchordcomparisonprogram():

    while True:
        print("\nEqual Chord Comparison Program")
        print("1. Compare two chords")
        print("2. Find distance of equal chords from center")
        print("3. Find chord length using radius and distance")
        print("4. Find central angle of equal chords")
        print("5. Compare multiple chords")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                chord1 = float(input("Enter first chord length: "))
                chord2 = float(input("Enter second chord length: "))

                if min(chord1, chord2) <= 0:
                    print("Chord lengths must be positive.")
                    continue

                if math.isclose(chord1, chord2):
                    print("Both chords are equal.")
                elif chord1 > chord2:
                    print("First chord is longer.")
                else:
                    print("Second chord is longer.")

                print("Length difference =", round(abs(chord1 - chord2), 4))

            elif choice == "2":
                radius = float(input("Enter circle radius: "))
                chord = float(input("Enter length of each equal chord: "))

                if radius <= 0 or not 0 < chord <= 2 * radius:
                    print("Enter valid radius and chord length.")
                    continue

                distance = math.sqrt(radius**2 - (chord / 2)**2)

                print("Distance of first chord =", round(distance, 4))
                print("Distance of second chord =", round(distance, 4))
                print("Equal chords are equidistant from the center.")

            elif choice == "3":
                radius = float(input("Enter circle radius: "))
                distance1 = float(input("Enter first chord's distance from center: "))
                distance2 = float(input("Enter second chord's distance from center: "))

                if radius <= 0 or not (
                    0 <= distance1 < radius and 0 <= distance2 < radius
                ):
                    print("Distances must be non-negative and less than radius.")
                    continue

                chord1 = 2 * math.sqrt(radius**2 - distance1**2)
                chord2 = 2 * math.sqrt(radius**2 - distance2**2)

                print("First chord length =", round(chord1, 4))
                print("Second chord length =", round(chord2, 4))

                if math.isclose(chord1, chord2):
                    print("Both chords are equal.")
                else:
                    print("The chords are unequal.")

            elif choice == "4":
                radius = float(input("Enter circle radius: "))
                chord = float(input("Enter length of each equal chord: "))

                if radius <= 0 or not 0 < chord <= 2 * radius:
                    print("Enter valid radius and chord length.")
                    continue

                angle = 2 * math.degrees(math.asin(chord / (2 * radius)))

                print("Central angle of first chord =", round(angle, 4), "degrees")
                print("Central angle of second chord =", round(angle, 4), "degrees")

            elif choice == "5":
                n = int(input("Enter number of chords: "))

                if n < 2:
                    print("Enter at least two chords.")
                    continue

                chords = []

                for i in range(n):
                    length = float(input(f"Enter chord {i + 1} length: "))

                    if length <= 0:
                        print("Chord lengths must be positive.")
                        break

                    chords.append(length)

                else:
                    for i in range(n):
                        for j in range(i + 1, n):
                            if math.isclose(chords[i], chords[j]):
                                print(f"Chord {i + 1} and Chord {j + 1} are equal.")

                    print("Longest chord =", max(chords))
                    print("Shortest chord =", min(chords))

            elif choice == "6":
                print("Program ended.")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Enter valid numerical values.")

equalchordcomparisonprogram()