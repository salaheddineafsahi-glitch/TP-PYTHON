chaine = input("Entrez une chaîne de caractères : ")
inverse = ""

for i in range(len(chaine) - 1, -1, -1):
    inverse += chaine[i]

print("Chaîne inversée :", inverse)