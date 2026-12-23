N = int(input("Entrez un entier N : "))

for nb in range(2, N + 1):
    est_premier = True
    for d in range(2, nb):
        if nb % d == 0:
            est_premier = False
            break
    if est_premier:
        print(nb)