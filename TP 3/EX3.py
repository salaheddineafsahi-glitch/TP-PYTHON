n = int(input("Entrez un entier : "))
val = abs(n)

if val == 0:
    compteur = 1
else:
    compteur = 0
    while val > 0:
        val //= 10
        compteur += 1

print("Nombre de chiffres :", compteur)