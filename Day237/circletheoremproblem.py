import math
import random

def circletheoremproblem():

    while True:
        print("\nCircle Theorem Problem Generator")
        print("1. Angle at Centre Theorem")
        print("2. Angle in a Semicircle")
        print("3. Angles in the Same Segment")
        print("4. Cyclic Quadrilateral Theorem")
        print("5. Tangent Radius Theorem")
        print("6. Intersecting Chords Theorem")
        print("7. Tangent-Secant Theorem")
        print("8. Generate Random Circle Problem")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            angle = random.randint(20, 160)
            answer = angle / 2
            print("Problem: The angle at the centre is", angle, "degrees.")
            print("Find the angle at the circumference.")
            print("Answer =", answer, "degrees")

        elif choice == "2":
            print("Problem: AB is the diameter of a circle and C is a point")
            print("on the circumference. Find angle ACB.")
            print("Answer = 90 degrees")

        elif choice == "3":
            angle = random.randint(25, 85)
            print("Problem: Two angles are in the same segment of a circle.")
            print("One angle is", angle, "degrees. Find the other angle.")
            print("Answer =", angle, "degrees")

        elif choice == "4":
            angle = random.randint(40, 140)
            answer = 180 - angle
            print("Problem: One angle of a cyclic quadrilateral is", angle, "degrees.")
            print("Find its opposite angle.")
            print("Answer =", answer, "degrees")

        elif choice == "5":
            radius = random.randint(3, 15)
            print("Problem: A tangent touches a circle at point P.")
            print("The radius OP is", radius, "units.")
            print("Find the angle between OP and the tangent.")
            print("Answer = 90 degrees")

        elif choice == "6":
            a = random.randint(2, 10)
            b = random.randint(2, 10)
            c = random.randint(2, 10)
            d = (a * b) / c

            print("Problem: Two chords intersect inside a circle.")
            print("Their segments are", a, "and", b, "units.")
            print("The segments of the second chord are", c, "and x.")
            print("Find x.")
            print("Answer =", d, "units")

        elif choice == "7":
            tangent = random.randint(3, 12)
            external = random.randint(2, 10)
            secant = (tangent ** 2 / external) + external

            print("Problem: A tangent and a secant are drawn from")
            print("the same external point.")
            print("Tangent length =", tangent, "units.")
            print("External secant segment =", external, "units.")
            print("Find the whole secant length.")
            print("Answer =", secant, "units")

        elif choice == "8":
            problems = [
                "The angle at the centre is twice the angle at the circumference.",
                "The angle in a semicircle is 90 degrees.",
                "Opposite angles of a cyclic quadrilateral add up to 180 degrees.",
                "A tangent is perpendicular to the radius at the point of contact.",
                "Angles in the same segment are equal."
            ]

            print("Random Circle Theorem Problem:")
            print(random.choice(problems))

        elif choice == "9":
            print("Exiting Circle Theorem Problem Generator.")
            break

        else:
            print("Invalid choice. Please try again.")

circletheoremproblem()