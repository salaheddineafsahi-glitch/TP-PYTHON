patient = {
    "id": "P001",
    "nom": "Ahmed",
    "age": 25,
    "taille": 1.75,
    "poids": 70.5,
    "groupe_sanguin": "O+",
}

print(" Dictionnaire complet :", patient)

print(" Nom :", patient["nom"])

print(" Âge :", patient["age"])

print(" Groupe sanguin :", patient["groupe_sanguin"])

patient["poids"] = 72.0
print(" Nouveau poids :", patient["poids"])

patient["sexe"] = "M"
print(" Après ajout de 'sexe' :", patient)

del patient["taille"]
print(" Après suppression de 'taille' :", patient)

print(" Clés :", list(patient.keys()))

print(" Valeurs :", list(patient.values()))

print("1 Parcours du dictionnaire :")
for cle, valeur in patient.items():
  print(f"    {cle} : {valeur}")
