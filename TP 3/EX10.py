n = int(input("Entrez un entier positif : "))
temp = n
somme_fact = 0

while temp > 0:
    chiffre = temp % 10
    fact = 1
    for i in range(1, chiffre + 1):
        fact *= i
    somme_fact += fact
    temp //= 10

if n == 0:
    somme_fact = 1

if somme_fact == n:
    print(n, "est un nombre fort (Strong number).")
else:
    print(n, "n'est pas un nombre fort.")