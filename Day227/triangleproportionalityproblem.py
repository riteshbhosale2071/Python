import math

def triangleproportionalityproblem():
    print("Triangle Proportionality Problem Solver")
    print("1. Basic Proportionality Theorem (BPT)")
    print("2. Find Missing Side Using Proportions")
    print("3. Verify Triangle Proportionality")
    print("4. Calculate Scale Factor")
    print("5. Calculate Area Ratio")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        ab = float(input("Enter AB: "))
        ac = float(input("Enter AC: "))
        ad = float(input("Enter AD: "))

        if min(ab, ac, ad) <= 0 or ad >= ac or ab >= ac:
            print("Invalid measurements.")
            return

        ae = (ab * ad) / ac
        print("Length AE =", round(ae, 2))

    elif choice == "2":
        a = float(input("Enter first proportional side: "))
        b = float(input("Enter corresponding side: "))
        c = float(input("Enter second proportional side: "))

        if min(a, b, c) <= 0:
            print("All sides must be positive.")
            return

        missing = (b * c) / a
        print("Missing Side =", round(missing, 2))

    elif choice == "3":
        ab = float(input("Enter AB: "))
        ac = float(input("Enter AC: "))
        ad = float(input("Enter AD: "))
        ae = float(input("Enter AE: "))

        if min(ab, ac, ad, ae) <= 0 or ad >= ab or ae >= ac:
            print("Invalid measurements.")
            return

        if math.isclose(ad / ab, ae / ac, rel_tol=1e-6):
            print("The sides are proportional. DE is parallel to BC (under BPT conditions).")
        else:
            print("The sides are not proportional.")

    elif choice == "4":
        original = float(input("Enter original side length: "))
        enlarged = float(input("Enter corresponding enlarged side length: "))

        if original <= 0 or enlarged <= 0:
            print("Side lengths must be positive.")
            return

        scale = enlarged / original
        print("Scale Factor =", round(scale, 4))

    elif choice == "5":
        side1 = float(input("Enter first triangle side: "))
        side2 = float(input("Enter corresponding second triangle side: "))

        if side1 <= 0 or side2 <= 0:
            print("Side lengths must be positive.")
            return

        ratio = (side1 / side2) ** 2
        print("Area Ratio =", round(ratio, 4), ": 1")

    else:
        print("Invalid choice.")

triangleproportionalityproblem()