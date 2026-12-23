ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]

ID_uniques = set(ID)

print(" Identifiants uniques :", ID_uniques)

print(" Nombre d'identifiants uniques :", len(ID_uniques))

nb_liste = len(ID)
nb_ensemble = len(ID_uniques)
print(f"4. Liste : {nb_liste} éléments | Ensemble : {nb_ensemble} éléments")
print(f"   Différence (nombre de doublons) : {nb_liste - nb_ensemble}")

doublons = set()
for equipement in ID:
    if ID.count(equipement) > 1:
        doublons.add(equipement)

print(" Identifiants en double :", doublons)

