qt = int(input("Entrez la quantité achetée : "))
PU = float(input("Entrez le prix unitaire : "))

PT= qt * PU
reduction = PT * 0.15
prix_final = PT - reduction

print("Prix total avant réduction :", PT)
print("Montant de la réduction (15%) :", reduction)
print("Prix final à payer :", prix_final)