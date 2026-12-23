chaine = input("Entrez une chaîne de caractères : ")
uniques = ""

for c in chaine:
    if c not in uniques:
        uniques += c

print("Caractères uniques :", uniques)