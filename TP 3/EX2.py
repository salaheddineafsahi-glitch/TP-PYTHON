X = int(input("Entrez l'entier X : "))
N = int(input("Entrez l'entier N : "))

resultat = 1
for _ in range(N):
    resultat *= X

print("Le résultat de X^N est :", resultat)