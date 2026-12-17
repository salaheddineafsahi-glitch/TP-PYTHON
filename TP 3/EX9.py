chaine = input("Entrez une chaîne de caractères : ")
nettoyee = chaine.replace(" ", "").lower()
if nettoyee == nettoyee[::-1]:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")