chaine = input("Entrez une chaîne de caractères : ")
car = input("Entrez un caractère : ")

compteur = 0
for c in chaine:
    if c == car:
        compteur += 1

print("Nombre d'occurrences :", compteur)