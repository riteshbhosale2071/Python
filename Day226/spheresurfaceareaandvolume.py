import math

def spheresurfaceareaandvolume():
    print("Sphere Surface Area and Volume Calculator")
    print("1. Calculate Surface Area")
    print("2. Calculate Volume")
    print("3. Calculate Radius from Surface Area")
    print("4. Calculate Radius from Volume")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        radius = float(input("Enter sphere radius: "))
        if radius <= 0:
            print("Radius must be positive.")
            return
        area = 4 * math.pi * radius ** 2
        print("Surface Area =", round(area, 2), "square units")

    elif choice == "2":
        radius = float(input("Enter sphere radius: "))
        if radius <= 0:
            print("Radius must be positive.")
            return
        volume = (4 / 3) * math.pi * radius ** 3
        print("Volume =", round(volume, 2), "cubic units")

    elif choice == "3":
        area = float(input("Enter sphere surface area: "))
        if area <= 0:
            print("Surface area must be positive.")
            return
        radius = math.sqrt(area / (4 * math.pi))
        print("Radius =", round(radius, 2), "units")

    elif choice == "4":
        volume = float(input("Enter sphere volume: "))
        if volume <= 0:
            print("Volume must be positive.")
            return
        radius = ((3 * volume) / (4 * math.pi)) ** (1 / 3)
        print("Radius =", round(radius, 2), "units")

    else:
        print("Invalid choice.")

spheresurfaceareaandvolume()