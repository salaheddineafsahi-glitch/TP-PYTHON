
a = float(input("Entrez la valeur de a : "))
b = float(input("Entrez la valeur de b : "))
c = float(input("Entrez la valeur de c : "))

if a == 0:
    if b == 0:
        if c == 0:
            print("Tout nombre réel est solution (infinité de solutions).")
        else:
            print("Aucune solution dans R.")
    else:
        x = -c / b
        print("Équation du 1er degré. Solution unique : x =", x)

else:
    delta = b**2 - 4 * a * c
    print("Le discriminant delta =", delta)

    if delta > 0:
        racine_delta = delta**0.5
        x1 = (-b - racine_delta) / (2 * a)
        x2 = (-b + racine_delta) / (2 * a)
        print("Deux solutions réelles distinctes :")
        print("x1 =", x1)
        print("x2 =", x2)
    elif delta == 0:
        x0 = -b / (2 * a)
        print("Une solution réelle double : x0 =", x0)
    else:
        print("Aucune solution réelle (delta < 0).")