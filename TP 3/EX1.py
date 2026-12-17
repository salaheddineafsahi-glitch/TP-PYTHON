N = int(input("Entrez un entier N : "))

while N <= 0:
    print("N doit être strictement positif.")
    N = int(input("Entrez un entier N : "))

S = 0.0
for i in range(1, N + 1):
    S += 1 / i

print("La somme S est :", S)