def completemathematicspart2():
    import math

    while True:
        print("\nCOMPLETE MATHEMATICS PART 2 :")
        print("1. Trigonometry Calculator")
        print("2. Height and Distance Calculator")
        print("3. Coordinate Geometry Calculator")
        print("4. Mensuration Calculator")
        print("5. Circle Geometry Calculator")
        print("6. Arc, Sector and Segment Calculator")
        print("7. Three-Dimensional Geometry Calculator")
        print("8. Similarity and Proportionality Calculator")
        print("9. Pythagorean Theorem Calculator")
        print("10. Statistics Calculator")
        print("11. Percentage and Ratio Calculator")
        print("12. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                angle = float(input("Enter angle in degrees: "))
                rad = math.radians(angle)
                s, c = math.sin(rad), math.cos(rad)
                print("Sine =", s)
                print("Cosine =", c)
                print("Tangent =", "Undefined" if abs(c) < 1e-10 else s / c)
                print("Cosecant =", "Undefined" if abs(s) < 1e-10 else 1 / s)
                print("Secant =", "Undefined" if abs(c) < 1e-10 else 1 / c)
                print("Cotangent =", "Undefined" if abs(s) < 1e-10 else c / s)

            elif choice == "2":
                distance = float(input("Enter horizontal distance: "))
                angle = float(input("Enter angle of elevation: "))
                observer = float(input("Enter observer height: "))
                if distance <= 0 or observer < 0 or not 0 < angle < 90:
                    raise ValueError("Invalid measurements.")
                height = distance * math.tan(math.radians(angle)) + observer
                print("Total object height =", height)

            elif choice == "3":
                print("1. Distance between two points")
                print("2. Midpoint")
                print("3. Slope")
                print("4. Section formula")
                option = input("Choose operation: ")
                x1, y1 = map(float, input("Enter first point (x y): ").split())
                x2, y2 = map(float, input("Enter second point (x y): ").split())

                if option == "1":
                    print("Distance =", math.hypot(x2 - x1, y2 - y1))
                elif option == "2":
                    print("Midpoint =", ((x1 + x2) / 2, (y1 + y2) / 2))
                elif option == "3":
                    if x2 == x1:
                        print("Slope is undefined.")
                    else:
                        print("Slope =", (y2 - y1) / (x2 - x1))
                elif option == "4":
                    m = float(input("Enter first ratio value m: "))
                    n = float(input("Enter second ratio value n: "))
                    if m + n == 0:
                        raise ValueError("m + n cannot be zero.")
                    x = (m * x2 + n * x1) / (m + n)
                    y = (m * y2 + n * y1) / (m + n)
                    print("Section point =", (x, y))
                else:
                    print("Invalid operation.")

            elif choice == "4":
                print("1. Square")
                print("2. Rectangle")
                print("3. Triangle")
                print("4. Circle")
                option = input("Choose shape: ")

                if option == "1":
                    a = float(input("Enter side: "))
                    if a <= 0:
                        raise ValueError("Side must be positive.")
                    print("Area =", a ** 2)
                    print("Perimeter =", 4 * a)

                elif option == "2":
                    l = float(input("Enter length: "))
                    w = float(input("Enter width: "))
                    if min(l, w) <= 0:
                        raise ValueError("Dimensions must be positive.")
                    print("Area =", l * w)
                    print("Perimeter =", 2 * (l + w))

                elif option == "3":
                    a, b, c = map(float, input("Enter three sides: ").split())
                    if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
                        raise ValueError("Invalid triangle sides.")
                    s = (a + b + c) / 2
                    print("Area =", math.sqrt(s * (s-a) * (s-b) * (s-c)))
                    print("Perimeter =", a + b + c)

                elif option == "4":
                    r = float(input("Enter radius: "))
                    if r <= 0:
                        raise ValueError("Radius must be positive.")
                    print("Area =", math.pi * r ** 2)
                    print("Circumference =", 2 * math.pi * r)
                else:
                    print("Invalid shape.")

            elif choice == "5":
                r = float(input("Enter circle radius: "))
                angle = float(input("Enter central angle in degrees: "))
                if r <= 0 or not 0 <= angle <= 360:
                    raise ValueError("Invalid radius or angle.")
                theta = math.radians(angle)
                print("Diameter =", 2 * r)
                print("Circumference =", 2 * math.pi * r)
                print("Circle area =", math.pi * r ** 2)
                print("Arc length =", r * theta)
                print("Chord length =", 2 * r * math.sin(theta / 2))

            elif choice == "6":
                r = float(input("Enter radius: "))
                angle = float(input("Enter central angle in degrees: "))
                if r <= 0 or not 0 <= angle <= 360:
                    raise ValueError("Invalid radius or angle.")
                theta = math.radians(angle)
                minor = min(theta, 2 * math.pi - theta)
                sector = 0.5 * r ** 2 * theta
                minor_segment = 0.5 * r ** 2 * (minor - math.sin(minor))
                print("Sector area =", sector)
                print("Minor segment area =", minor_segment)
                print("Major segment area =", math.pi * r ** 2 - minor_segment)
                print("Arc length =", r * theta)

            elif choice == "7":
                print("1. Cube")
                print("2. Cuboid")
                print("3. Cylinder")
                print("4. Cone")
                print("5. Sphere")
                print("6. Hemisphere")
                option = input("Choose solid: ")

                if option == "1":
                    a = float(input("Enter side: "))
                    if a <= 0:
                        raise ValueError("Side must be positive.")
                    print("Volume =", a ** 3)
                    print("Total surface area =", 6 * a ** 2)

                elif option == "2":
                    l, w, h = map(float, input("Enter length, width and height: ").split())
                    if min(l, w, h) <= 0:
                        raise ValueError("Dimensions must be positive.")
                    print("Volume =", l * w * h)
                    print("Total surface area =", 2 * (l*w + w*h + h*l))

                elif option in ("3", "4", "5", "6"):
                    r = float(input("Enter radius: "))
                    if r <= 0:
                        raise ValueError("Radius must be positive.")

                    if option == "5":
                        print("Volume =", 4 * math.pi * r ** 3 / 3)
                        print("Surface area =", 4 * math.pi * r ** 2)

                    elif option == "6":
                        print("Volume =", 2 * math.pi * r ** 3 / 3)
                        print("Curved surface area =", 2 * math.pi * r ** 2)
                        print("Total surface area =", 3 * math.pi * r ** 2)

                    else:
                        h = float(input("Enter height: "))
                        if h <= 0:
                            raise ValueError("Height must be positive.")
                        if option == "3":
                            curved = 2 * math.pi * r * h
                            print("Volume =", math.pi * r ** 2 * h)
                            print("Total surface area =", curved + 2 * math.pi * r ** 2)
                        else:
                            slant = math.hypot(r, h)
                            curved = math.pi * r * slant
                            print("Slant height =", slant)
                            print("Volume =", math.pi * r ** 2 * h / 3)
                            print("Total surface area =", curved + math.pi * r ** 2)
                else:
                    print("Invalid solid.")

            elif choice == "8":
                print("1. Find similar triangle scale factor")
                print("2. Find proportional fourth value")
                option = input("Choose operation: ")

                if option == "1":
                    a = float(input("Enter first corresponding side: "))
                    b = float(input("Enter second corresponding side: "))
                    if a <= 0 or b <= 0:
                        raise ValueError("Sides must be positive.")
                    print("Scale factor =", b / a)

                elif option == "2":
                    a = float(input("Enter first value: "))
                    b = float(input("Enter corresponding value: "))
                    c = float(input("Enter third value: "))
                    if a == 0:
                        raise ValueError("First value cannot be zero.")
                    print("Fourth value =", b * c / a)
                else:
                    print("Invalid operation.")

            elif choice == "9":
                print("1. Find hypotenuse")
                print("2. Find missing perpendicular side")
                option = input("Choose operation: ")
                a = float(input("Enter first known side: "))
                b = float(input("Enter second known side: "))
                if a <= 0 or b <= 0:
                    raise ValueError("Side lengths must be positive.")

                if option == "1":
                    print("Hypotenuse =", math.hypot(a, b))
                elif option == "2":
                    if b >= a:
                        raise ValueError("Hypotenuse must be greater than the known side.")
                    print("Missing side =", math.sqrt(a ** 2 - b ** 2))
                else:
                    print("Invalid operation.")

            elif choice == "10":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                if not values:
                    raise ValueError("Enter at least one number.")
                mean = sum(values) / len(values)
                ordered = sorted(values)
                n = len(values)
                median = ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
                print("Count =", n)
                print("Mean =", mean)
                print("Median =", median)
                print("Minimum =", min(values))
                print("Maximum =", max(values))
                print("Range =", max(values) - min(values))
                print("Population variance =", sum((x - mean) ** 2 for x in values) / n)

            elif choice == "11":
                print("1. Percentage")
                print("2. Ratio simplification")
                print("3. Percentage increase or decrease")
                option = input("Choose operation: ")

                if option == "1":
                    value = float(input("Enter value: "))
                    total = float(input("Enter total: "))
                    if total == 0:
                        raise ValueError("Total cannot be zero.")
                    print("Percentage =", value / total * 100, "%")

                elif option == "2":
                    a = int(input("Enter first integer: "))
                    b = int(input("Enter second integer: "))
                    if a == 0 and b == 0:
                        raise ValueError("Both values cannot be zero.")
                    divisor = math.gcd(a, b)
                    print("Simplified ratio =", f"{a // divisor}:{b // divisor}")

                elif option == "3":
                    old = float(input("Enter original value: "))
                    new = float(input("Enter new value: "))
                    if old == 0:
                        raise ValueError("Original value cannot be zero.")
                    change = (new - old) / abs(old) * 100
                    print("Percentage change =", change, "%")
                    print("Increase" if change > 0 else "Decrease" if change < 0 else "No change")
                else:
                    print("Invalid operation.")

            elif choice == "12":
                print("Mathematics toolkit closed.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("Invalid input:", error)

completemathematicspart2()