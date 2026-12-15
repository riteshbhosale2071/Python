def containerfillingtimepredictor():
    while True:
        print("\nContainer Filling Time Predictor")
        print("1. Calculate Filling Time")
        print("2. Calculate Container Volume")
        print("3. Calculate Required Flow Rate")
        print("4. Calculate Remaining Filling Time")
        print("5. Calculate Filled Volume")
        print("6. Calculate Filling Percentage")
        print("7. Compare Two Filling Rates")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            volume = float(input("Enter container volume in liters: "))
            rate = float(input("Enter filling rate in liters per minute: "))

            if volume > 0 and rate > 0:
                time = volume / rate
                print("Filling Time =", time, "minutes")
            else:
                print("Volume and filling rate must be positive.")

        elif choice == "2":
            length = float(input("Enter container length: "))
            width = float(input("Enter container width: "))
            height = float(input("Enter container height: "))

            if length > 0 and width > 0 and height > 0:
                volume = length * width * height
                print("Container Volume =", volume, "cubic units")
            else:
                print("Dimensions must be positive.")

        elif choice == "3":
            volume = float(input("Enter required volume in liters: "))
            time = float(input("Enter available filling time in minutes: "))

            if volume > 0 and time > 0:
                rate = volume / time
                print("Required Flow Rate =", rate, "liters per minute")
            else:
                print("Volume and time must be positive.")

        elif choice == "4":
            total = float(input("Enter total container volume in liters: "))
            filled = float(input("Enter already filled volume in liters: "))
            rate = float(input("Enter filling rate in liters per minute: "))

            if total > 0 and 0 <= filled <= total and rate > 0:
                remaining = total - filled
                time = remaining / rate
                print("Remaining Volume =", remaining, "liters")
                print("Remaining Filling Time =", time, "minutes")
            else:
                print("Enter valid volume and filling rate.")

        elif choice == "5":
            rate = float(input("Enter filling rate in liters per minute: "))
            time = float(input("Enter filling time in minutes: "))

            if rate > 0 and time >= 0:
                volume = rate * time
                print("Filled Volume =", volume, "liters")
            else:
                print("Rate must be positive and time cannot be negative.")

        elif choice == "6":
            total = float(input("Enter container capacity in liters: "))
            filled = float(input("Enter filled volume in liters: "))

            if total > 0 and 0 <= filled <= total:
                percentage = (filled / total) * 100
                print("Filling Percentage =", percentage, "%")
            else:
                print("Enter valid container capacity and filled volume.")

        elif choice == "7":
            rate1 = float(input("Enter first filling rate: "))
            rate2 = float(input("Enter second filling rate: "))
            volume = float(input("Enter container volume in liters: "))

            if rate1 > 0 and rate2 > 0 and volume > 0:
                time1 = volume / rate1
                time2 = volume / rate2

                print("Time with First Rate =", time1, "minutes")
                print("Time with Second Rate =", time2, "minutes")

                if rate1 > rate2:
                    print("First rate fills the container faster.")
                elif rate2 > rate1:
                    print("Second rate fills the container faster.")
                else:
                    print("Both rates take equal time.")
            else:
                print("All values must be positive.")

        elif choice == "8":
            print("Exiting Container Filling Time Predictor.")
            break

        else:
            print("Invalid choice. Please try again.")

containerfillingtimepredictor()