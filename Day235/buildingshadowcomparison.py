import math

def buildingshadowcomparison():

    while True:
        print("\nBuilding Shadow Comparison Tool:")
        print("1. Calculate Building Height Using Shadow")
        print("2. Compare Heights of Two Buildings")
        print("3. Calculate Shadow Length")
        print("4. Calculate Sun Angle")
        print("5. Compare Shadow Lengths")
        print("6. Calculate Building Height Using Similar Triangles")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            shadow = float(input("Enter building shadow length: "))
            angle = float(input("Enter angle of elevation of sun: "))

            if shadow <= 0 or not 0 < angle < 90:
                print("Enter valid shadow length and angle.")
            else:
                height = shadow * math.tan(math.radians(angle))
                print("Building Height:", round(height, 4))

        elif choice == "2":
            shadow1 = float(input("Enter first building shadow length: "))
            shadow2 = float(input("Enter second building shadow length: "))
            angle = float(input("Enter sun elevation angle: "))

            if shadow1 <= 0 or shadow2 <= 0 or not 0 < angle < 90:
                print("Enter valid measurements.")
            else:
                height1 = shadow1 * math.tan(math.radians(angle))
                height2 = shadow2 * math.tan(math.radians(angle))

                print("First Building Height:", round(height1, 4))
                print("Second Building Height:", round(height2, 4))

                if height1 > height2:
                    print("First building is taller.")
                elif height2 > height1:
                    print("Second building is taller.")
                else:
                    print("Both buildings have equal heights.")

        elif choice == "3":
            height = float(input("Enter building height: "))
            angle = float(input("Enter sun elevation angle: "))

            if height <= 0 or not 0 < angle < 90:
                print("Enter valid height and angle.")
            else:
                shadow = height / math.tan(math.radians(angle))
                print("Shadow Length:", round(shadow, 4))

        elif choice == "4":
            height = float(input("Enter building height: "))
            shadow = float(input("Enter shadow length: "))

            if height <= 0 or shadow <= 0:
                print("Enter positive measurements.")
            else:
                angle = math.degrees(math.atan(height / shadow))
                print("Sun Elevation Angle:", round(angle, 4), "degrees")

        elif choice == "5":
            shadow1 = float(input("Enter first shadow length: "))
            shadow2 = float(input("Enter second shadow length: "))

            if shadow1 <= 0 or shadow2 <= 0:
                print("Enter positive shadow lengths.")
            else:
                difference = abs(shadow1 - shadow2)

                print("First Shadow:", shadow1)
                print("Second Shadow:", shadow2)
                print("Shadow Length Difference:", round(difference, 4))

                if shadow1 > shadow2:
                    print("First shadow is longer.")
                elif shadow2 > shadow1:
                    print("Second shadow is longer.")
                else:
                    print("Both shadows are equal.")

        elif choice == "6":
            reference_height = float(input("Enter reference object height: "))
            reference_shadow = float(input("Enter reference shadow length: "))
            building_shadow = float(input("Enter building shadow length: "))

            if reference_height <= 0 or reference_shadow <= 0 or building_shadow <= 0:
                print("Enter positive measurements.")
            else:
                building_height = (reference_height * building_shadow) / reference_shadow
                print("Estimated Building Height:", round(building_height, 4))

        elif choice == "7":
            print("Exiting Building Shadow Comparison Tool.")
            break

        else:
            print("Invalid choice. Please try again.")

buildingshadowcomparison()