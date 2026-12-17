n = int(input("Entrez un entier positif : "))
somme_diviseurs = 0

for i in range(1, n):
    if n % i == 0:
        somme_diviseurs += i

if n > 0 and somme_diviseurs == n:
    print(n, "est un nombre parfait.")
else:
    print(n, "n'est pas un nombre parfait.")