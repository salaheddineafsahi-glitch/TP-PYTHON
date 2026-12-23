n = int(input("Entrez un entier positif : "))

temp = n
nb_chiffres = 0
if temp == 0:
    nb_chiffres = 1
else:
    while temp > 0:
        temp //= 10
        nb_chiffres += 1
temp = n
somme = 0
while temp > 0:
    chiffre = temp % 10
    somme += chiffre ** nb_chiffres
    temp //= 10

if somme == n:
    print(n, "est un nombre d'Armstrong.")
else:
    print(n, "n'est pas un nombre d'Armstrong.")