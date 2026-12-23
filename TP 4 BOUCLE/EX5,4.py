N = int(input("Entrez la valeur de N : "))

print(f"Les nombres d'Armstrong entre 1 et {N} sont :")

for num in range(1, N + 1):
    temp = num
    nb_chiffres = 0
    while temp > 0:
        temp //= 10
        nb_chiffres += 1
    temp = num
    somme = 0
    while temp > 0:
        chiffre = temp % 10
        somme += chiffre ** nb_chiffres
        temp //= 10
    if somme == num:
        print(num)